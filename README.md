# DraftTour assets

Models and materials for [DraftTour](https://github.com/orcamedia/drafttour), beyond the starter set that comes with the app. DraftTour turns floor plans into drawings, schedules and 3D tours.

## What is here

| Library | Models | What it holds | Licence |
| --- | --- | --- | --- |
| [poly-haven](poly-haven) | 34 | Furniture, plants and decoration from [Poly Haven](https://polyhaven.com), made lighter for the web | [CC0 1.0](poly-haven/LICENCE.md) |

![The 34 models of the poly-haven library](poly-haven/preview.webp)

DraftTour 2026.12 still carries its own copy of these 34 models. The plan is for the app to take them from here, so that the app's own repository stays small and collections can grow without a new version of the app.

## How a library is laid out

A library is a plain folder, the same as the studio library that DraftTour's Library screen keeps:

    library.json          what is known about each model: name, group, size, where it comes from and its licence
    models/<id>.glb       the model
    pictures/<id>.webp    its small picture
    CREDITS.md            the same credits as a page, written by tools/check.py
    LICENCE.md            the licence of everything in the folder

Each library is one folder at the top of this repository.

## Use a model in DraftTour

In Studio, open **Library**, choose **Add models**, and pick the `.glb` files you want from a library's `models` folder. DraftTour measures each model and draws its picture. Note its source and licence in the model's details: [CREDITS.md](poly-haven/CREDITS.md) has them.

Connecting a whole library by its address is planned and not built yet.

## Add a model

1. **Only what may be passed on.** A model goes in when its licence lets anyone use, change and pass it on, also commercially: CC0, CC BY, or your own work that you give away. Nothing bought, and nothing that belongs to a studio or a client.
2. **Light enough for a phone.** A `.glb` of 24 MB at most. The models here have 7,000 triangles or fewer and are under 2 MB each.
3. **Let DraftTour make the entry.** Add the model in DraftTour's Library screen, then copy its three parts from your library folder to the library here: the entry in `library.json`, `models/<id>.glb` and `pictures/<id>.webp`.
4. **Say where it is from.** In its entry, fill `source` (its name where you got it), `link` (its page), `by` (who made it) and `licence` (the licence first, then anything that was changed).
5. **Check.** Run `python tools/check.py --write`. It checks every library and writes `CREDITS.md` again. GitHub runs the same check on every pull request.

A new collection is a new folder with these parts and its own `LICENCE.md`.

**A published model stays as it is.** Plans name a model by its id, and DraftTour takes a file only when it has the checksum it knows. So a model here is not changed, renamed or removed: a better version is added under a new id. `python tools/check.py --since main` says when a change breaks this, and GitHub runs it on every pull request.

## Licences

- **Models and pictures:** each library says its own in its `LICENCE.md`. The poly-haven library is CC0 1.0.
- **The scripts in `tools`:** [MIT](tools/LICENSE).

## For AI agents

[.agents/skills/drafttour-assets/SKILL.md](.agents/skills/drafttour-assets/SKILL.md) tells an agent how to add and check models here.
