"""Check every library in this repository, and write its list of credits and the list of all libraries.

    python tools/check.py                  # says what is wrong, and ends with 1 when something is
    python tools/check.py --write          # also writes CREDITS.md of each library, and collections.json, again
    python tools/check.py --since main     # also says which models were changed or removed since that version in git

A model that is published stays as it is, under its name: plans and versions of DraftTour name it, and DraftTour takes a
file only when it has the checksum it knows. A better version of a model gets a new name.

A library is a folder with a library.json, as DraftTour's Library screen keeps one:

    library.json          its name, what it holds and its licence, and what is known about each model
    models/<id>.glb       the model
    pictures/<id>.webp    its small picture

collections.json at the top lists every library with its name and size. DraftTour reads it to show what can be downloaded,
and calls a library that it downloads a collection.

Nothing but Python is needed.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = r'[a-z0-9][a-z0-9_-]{0,63}'
MOST = 24 * 1024 * 1024                                    # bytes of one model: what DraftTour takes
NEEDED = 'name', 'group', 'type', 'size', 'triangles', 'bytes', 'sha256', 'licence', 'source', 'by'
SAID = 'name', 'about', 'licence'                          # what a library says about itself, for the list of all of them
TAKEN = 'models',                                          # no name for a library: DraftTour reads models/<id>.glb as a model of the studio


def credits(listed):
    """The credits of a library as a page: one row for each model."""
    rows = ['# Credits', '', 'Every model here, where it comes from, who made it and its licence.', '',
            '| Model | File | From | By | Licence |', '| --- | --- | --- | --- | --- |']
    for key, m in sorted(listed.items(), key=lambda item: item[1].get('name', item[0]).lower()):
        licence = str(m.get('licence', '')).split('. ')[0].rstrip('.')          # its first sentence names the licence
        rows.append(f'| {m.get("name", key)} | `models/{key}.glb` | {m.get("link") or m.get("source", "")} | {m.get("by", "")} | {licence} |')
    return '\n'.join(rows) + '\n'


def check(folder, write=False):
    """What is wrong with one library, as sentences."""
    wrong, name = [], folder.name
    try:
        found = json.loads((folder / 'library.json').read_text(encoding='utf-8'))
        listed = found['models']
        assert found.get('format') == 1 and isinstance(listed, dict) and all(isinstance(m, dict) for m in listed.values())
    except (OSError, ValueError, KeyError, AssertionError):
        return [f'{name}/library.json cannot be read as a list of models in format 1.']
    if not re.fullmatch(ID, name) or name in TAKEN:
        wrong.append(f'"{name}" is no name for a library. Use small letters, digits, _ and -, and not "{TAKEN[0]}".')
    for field in SAID:
        if not isinstance(found.get(field), str) or not 0 < len(found[field].strip()) <= 200:
            wrong.append(f'{name}/library.json does not say its {field} at the top, in 200 letters at most.')
    for key, m in listed.items():
        if not re.fullmatch(ID, key):
            wrong.append(f'{name}: "{key}" is no name for a model. Use small letters, digits, _ and -.')
            continue
        missing = [field for field in NEEDED if m.get(field) in (None, '', [])]
        if missing:
            wrong.append(f'{name}: {key} does not say its {", ".join(missing)}.')
        size = m.get('size')
        if not (isinstance(size, list) and len(size) == 3 and all(type(v) in (int, float) and v > 0 for v in size)):
            wrong.append(f'{name}: {key} needs its size as width, height and depth in millimetres.')
        model = folder / 'models' / f'{key}.glb'
        if not model.is_file():
            wrong.append(f'{name}: models/{key}.glb is missing.')
        else:
            content = model.read_bytes()
            if content[:4] != b'glTF':
                wrong.append(f'{name}: models/{key}.glb is no .glb model.')
            if len(content) > MOST:
                wrong.append(f'{name}: models/{key}.glb is larger than {MOST // 1024 ** 2} MB.')
            if len(content) != m.get('bytes') or hashlib.sha256(content).hexdigest() != m.get('sha256'):
                wrong.append(f'{name}: models/{key}.glb is not the file that library.json describes. Its bytes or sha256 differ.')
        picture = folder / 'pictures' / f'{key}.webp'
        if not picture.is_file():
            wrong.append(f'{name}: pictures/{key}.webp is missing.')
        elif (lambda head: head[:4] != b'RIFF' or head[8:12] != b'WEBP')(picture.read_bytes()[:12]):
            wrong.append(f'{name}: pictures/{key}.webp is no WebP picture.')
    for kind, ending in ('models', '.glb'), ('pictures', '.webp'):
        for file in sorted((folder / kind).glob('*')) if (folder / kind).is_dir() else []:
            if file.name.startswith('.'):
                continue
            if file.suffix != ending or file.stem not in listed:
                wrong.append(f'{name}: {kind}/{file.name} belongs to no model in library.json.')
    page = folder / 'CREDITS.md'
    if write:
        page.write_text(credits(listed), encoding='utf-8')
    elif not page.is_file() or page.read_text(encoding='utf-8') != credits(listed):
        wrong.append(f'{name}/CREDITS.md does not match library.json. Run: python tools/check.py --write')
    return wrong


def libraries():
    return sorted(file.parent for file in ROOT.glob('*/library.json'))


def listing(found):
    """collections.json: every library with what DraftTour shows before one is downloaded."""
    out = {}
    for folder in found:
        try:
            said = json.loads((folder / 'library.json').read_text(encoding='utf-8'))
            models = said['models']
            out[folder.name] = dict({field: str(said.get(field, '')).strip() for field in SAID}, models=len(models),
                                    bytes=sum(int(m.get('bytes') or 0) for m in models.values()))
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            pass                                           # check() says what is wrong with it
    return json.dumps(dict(format=1, collections=out), ensure_ascii=False, indent=1) + '\n'


def since(version):
    """What was published at this version in git and is now another file, or gone, as sentences."""
    if not version.strip('0'):                             # GitHub's name for "nothing before this"
        return []
    git = lambda *words: subprocess.run(['git', '-C', str(ROOT), *words], capture_output=True, text=True, encoding='utf-8')
    if git('rev-parse', '--verify', '--quiet', f'{version}^{{commit}}').returncode:
        return [f'There is no version "{version}" in git to compare with.']
    wrong = []
    for line in git('ls-tree', '--name-only', version).stdout.split():
        was = git('show', f'{version}:{line}/library.json')
        if was.returncode:
            continue                                       # not a library then
        try:
            before = json.loads(was.stdout)['models']
            now = json.loads((ROOT / line / 'library.json').read_text(encoding='utf-8'))['models']
        except (OSError, ValueError, KeyError):
            wrong.append(f'{line}/library.json was a list of models at {version} and cannot be read as one now.')
            continue
        for key, m in before.items():
            if key not in now:
                wrong.append(f'{line}: {key} was published and is gone. Plans and versions of DraftTour may name it, so keep it.')
            elif now[key].get('sha256') != m.get('sha256'):
                wrong.append(f'{line}: models/{key}.glb was published and is another file now. Keep it as it was, and give the new one a new name.')
    return wrong


if __name__ == '__main__':
    found = libraries()
    wrong = [line for folder in found for line in check(folder, '--write' in sys.argv[1:])]
    if not found:
        wrong.append('There is no library here: no folder with a library.json.')
    index = ROOT / 'collections.json'
    if '--write' in sys.argv[1:]:
        index.write_text(listing(found), encoding='utf-8')
    elif not index.is_file() or index.read_text(encoding='utf-8') != listing(found):
        wrong.append('collections.json does not match the libraries. Run: python tools/check.py --write')
    if '--since' in sys.argv[1:-1]:
        wrong += since(sys.argv[sys.argv.index('--since') + 1])
    for line in wrong:
        print(line)
    if wrong:
        raise SystemExit(1)
    count = sum(len(json.loads((folder / 'library.json').read_text(encoding='utf-8'))['models']) for folder in found)
    print(f'{len(found)} {"library" if len(found) == 1 else "libraries"}, {count} models: all as they should be.')
