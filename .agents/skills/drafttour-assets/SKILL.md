---
name: drafttour-assets
description: Add, change or check 3D models and materials in the DraftTour assets repository. Use when asked to add a model or a collection for DraftTour, to move models out of the DraftTour app, or to fix credits, licences or pictures of models here.
---

# Work on DraftTour's assets

This repository holds models for DraftTour that are not part of the app's starter set. The app's own repository is `drafttour` (the starter models are in its `drafttour/library`). Model files that are not in the starter set belong here, not there.

## What a library is

Each folder at the top with a `library.json` is one library, in the format of DraftTour's studio library:

- `library.json`: `{"format": 1, "name": "...", "about": "...", "licence": "...", "models": {"<id>": {...}}}`. The id is the file name, small letters, digits, `_` and `-`, and never changes once people use it: plans name a model by its id.
- DraftTour offers each library as a collection to download, and a plan then names a model `<folder>/<id>`. So a folder's name never changes either, and no folder is called `models`.
- `collections.json` at the top lists every library with its name, model count and size. DraftTour reads it from the main branch, so a library is offered to everyone as soon as it is merged. `tools/check.py --write` writes it: never edit it by hand.
- `models/<id>.glb` and `pictures/<id>.webp`.
- `CREDITS.md`, written by the check. `LICENCE.md`, written by hand.

A piece that people walk under, such as a parasol or a pergola, has the type `decor` and `posts: [[x, z, radius], ...]`, in mm from its middle, front at the larger `z`: visitors walk around those.

Every entry needs `name`, `group`, `type`, `size` (width, height, depth in millimetres), `triangles`, `bytes`, `sha256`, `source`, `by` and `licence`. `link` is the page of the original. `hangs` and `rests` say where the app places the model, as in the app's `drafttour/library/models.json`.

## Before a model goes in

- Find its licence on the page it comes from, and read it. Take the model only when anyone may use, change and pass it on, also commercially. If you cannot find the licence, do not add the model: say so.
- Never add a model that was bought, or one that belongs to a studio or a client. This repository is public.
- Record the source, the page, the maker and the licence exactly as the page gives them. Do not guess a maker's name.

## Add or change a model

1. Let DraftTour make the entry: its Library screen (or `drafttour.collection.add` in the app's checkout) measures the model and stores the file unchanged. The Library screen also draws the picture.
2. Copy the entry, the `.glb` and the `.webp` into the library here. Fill `source`, `link`, `by`, `licence`, and `type`, `hangs`, `rests` where the app needs them.
3. Keep it light: a `.glb` of 24 MB at most. Aim for what is here already: 7,000 triangles or fewer and under 2 MB.
4. Run `python tools/check.py --write`, read what it says, and commit the model together with the changed `library.json`, `CREDITS.md` and `collections.json`.

Do not rename or remove an id, and do not replace the file under it: a published model stays as it is, and a better version gets a new id. `python tools/check.py --since main` fails when this is broken, and so does the check on GitHub. If a model has to go, for example because its licence turns out wrong, say so and let the user decide.

## Check

    python tools/check.py

It fails when a file is missing, is not what `library.json` describes, has no licence or maker, or when `CREDITS.md` or `collections.json` is out of date. GitHub runs it on every pull request.
