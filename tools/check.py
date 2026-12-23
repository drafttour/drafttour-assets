"""Check every library in this repository, and write its list of credits.

    python tools/check.py            # says what is wrong, and ends with 1 when something is
    python tools/check.py --write    # also writes CREDITS.md of each library again

A library is a folder with a library.json, as DraftTour's Library screen keeps one:

    library.json          what is known about each model
    models/<id>.glb       the model
    pictures/<id>.webp    its small picture

Nothing but Python is needed.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ID = r'[a-z0-9][a-z0-9_-]{0,63}'
MOST = 24 * 1024 * 1024                                    # bytes of one model: what DraftTour takes
NEEDED = 'name', 'group', 'type', 'size', 'triangles', 'bytes', 'sha256', 'licence', 'source', 'by'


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


if __name__ == '__main__':
    found = libraries()
    wrong = [line for folder in found for line in check(folder, '--write' in sys.argv[1:])]
    if not found:
        wrong.append('There is no library here: no folder with a library.json.')
    for line in wrong:
        print(line)
    if wrong:
        raise SystemExit(1)
    count = sum(len(json.loads((folder / 'library.json').read_text(encoding='utf-8'))['models']) for folder in found)
    print(f'{len(found)} {"library" if len(found) == 1 else "libraries"}, {count} models: all as they should be.')
