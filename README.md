# DraftTour assets

Models and materials for [DraftTour](https://github.com/orcamedia/drafttour), beyond the starter set that comes with the app. DraftTour turns floor plans into drawings, schedules and 3D tours.

## What is here

| Library | Models | What it holds | Licence |
| --- | --- | --- | --- |
| [poly-haven](poly-haven) | 34 | Furniture, plants and decoration from [Poly Haven](https://polyhaven.com), made lighter for the web | [CC0 1.0](poly-haven/LICENCE.md) |
| [classic](classic) | 32 | Carved wood and brass in Victorian and Gothic styles, from Poly Haven | [CC0 1.0](classic/LICENCE.md) |
| [farmhouse](farmhouse) | 22 | Painted and weathered country furniture, from Poly Haven | [CC0 1.0](farmhouse/LICENCE.md) |
| [industrial](industrial) | 21 | Metal, worn wood and caged lamps, from Poly Haven | [CC0 1.0](industrial/LICENCE.md) |
| [asian](asian) | 19 | Chinese hardwood furniture, brassware and lanterns, from Poly Haven | [CC0 1.0](asian/LICENCE.md) |
| [garden](garden) | 39 | Plants, flowers, rocks and planters from Poly Haven, and teak furniture, parasols, a pergola, a barbecue and an outdoor kitchen made for DraftTour | [CC0 1.0](garden/LICENCE.md) |
| [mid-century](mid-century) | 61 | Orbit: mid-century modern furniture, lamps and decoration for every room, made for DraftTour | [CC0 1.0](mid-century/LICENCE.md) |
| [contemporary](contemporary) | 40 | Onyx: dark contemporary furniture, lamps and decoration for every room and the balcony, made for DraftTour | [CC0 1.0](contemporary/LICENCE.md) |
| [coastal](coastal) | 26 | Lagoon: light coastal furniture in honey-coloured wood, cane and rattan, with lamps, a bathroom and a beach pavilion, made for DraftTour | [CC0 1.0](coastal/LICENCE.md) |
| [kids](kids) | 30 | Pebble: children's rooms in pale birch, white and soft colours, with a cot, beds, storage, a desk, toys and lamps, made for DraftTour | [CC0 1.0](kids/LICENCE.md) |
| [cafe](cafe) | 36 | Crema: cafes and restaurants in brown oak, bottle green, cognac leather, brass and terrazzo, with a counter, tables, wall seats, lamps and a terrace, made for DraftTour | [CC0 1.0](cafe/LICENCE.md) |
| [coffee-bar](coffee-bar) | 24 | Cortado: coffee bars, taprooms and cat cafes in pale ash, cane, travertine, black steel and clay, with bar chairs, stone tables, dividers, beer taps, a blossom tree and things for cats, made for DraftTour | [CC0 1.0](coffee-bar/LICENCE.md) |
| [maldives](maldives) | 23 | Maldives: trees and shrubs of the islands, from coconut palms, a banyan and a sea almond to bananas, yam, frangipani, bougainvillea and a hedge, made for DraftTour | [CC0 1.0](maldives/LICENCE.md) |

![The 34 models of the poly-haven library](poly-haven/preview.webp)

DraftTour comes with the 34 models of the poly-haven library. Its source code does not hold them any more: it takes them from here, once on a computer, and the apps for Mac and Windows have them inside.

![The 32 models of the classic library](classic/preview.webp)

![The 22 models of the farmhouse library](farmhouse/preview.webp)

![The 21 models of the industrial library](industrial/preview.webp)

![The 19 models of the asian library](asian/preview.webp)

![The 39 models of the garden library](garden/preview.webp)

The wall lantern hangs on a wall and gives light at night. The others stand on the ground, and the clay pots and small plants also on a terrace or a balcony. The cushions of the teak furniture follow `linen` in a palette; the teak and the parasols stay as they are. Visitors of a tour walk under the parasols and the pergola, and around their posts.

![The 61 models of the mid-century library](mid-century/preview.webp)

A plan names one of these as `mid-century/orbit_loveseat`. The wood and the upholstery follow a palette: `palette: {oak: "#c9a878", fabric: "#5a6b70"}` makes the set light oak and grey-blue. Without one it is walnut and ochre.

![The 40 models of the contemporary library](contemporary/preview.webp)

This one is `contemporary/onyx_sofa` and so on. Its wood, upholstery, leather and linen follow a palette too; its marble, dark stone, bronze and black metal stay as they are.

![The 26 models of the coastal library](coastal/preview.webp)

This one is `coastal/lagoon_slat_sofa` and so on. Its wood, upholstery and linen follow a palette; its cane, rattan, plaster, sea blue, aqua and coral stay as they are. The pavilion stands on the ground of a garden, 3.7 m wide under its roof.

![The 30 models of the kids library](kids/preview.webp)

This one is `kids/pebble_house_bed` and so on. Its wood, most of its green cloth, its linen and its white cloth follow a palette; its painted parts and its other cloths stay as they are, unless a piece is given colours of its own. Visitors walk over the rug and the train track.

![The 36 models of the cafe library](cafe/preview.webp)

This one is `cafe/crema_service_counter` and so on. Its wood and its leather follow a palette; its green and the other painted parts stay as they are, unless a piece is given colours of its own. The counters and the pastry case stand in one row, and the espresso machine, the grinders and the till are turned around to face the person behind them. The cases have a frame and no glass.

![The 24 models of the coffee-bar library](coffee-bar/preview.webp)

This one is `coffee-bar/cortado_cane_bar_chair` and so on. Its wood and its cushions follow a palette; its stone, steel and painted parts stay as they are, unless a piece is given colours of its own. It goes with the counters of `cafe`: the bar chair, the bar stool and the pieces for the bar fit a counter 1050 mm high. Glass is a pale solid colour.

![The 23 models of the maldives library](maldives/preview.webp)

This one is `maldives/maldives_coconut_palm` and so on. The trees are full size, up to 12 m high, and stand in a garden or on a beach. The bougainvillea for a wall has its flat side at the back, and the hedge is 2.4 m long and joins others like it. Visitors walk under the leaves and around the trunk; an older DraftTour keeps them out from under the whole tree. Its colours do not follow a palette.

## How a library is laid out

A library is a plain folder, the same as the studio library that DraftTour's Library screen keeps:

    library.json          its name, what it holds and its licence, then what is known about each model: name, group, size, where it comes from and its licence
    models/<id>.glb       the model
    pictures/<id>.webp    its small picture
    CREDITS.md            the same credits as a page, written by tools/check.py
    LICENCE.md            the licence of everything in the folder

Each library is one folder at the top of this repository.

## Use it in DraftTour

In Studio, open **Library**. Below your own models it lists every library here as a **collection**, with its picture, size and licence. **Download** takes a whole collection once. It is kept on your computer for every project, and a plan only names the models it uses, as `collection/id`. No project gets a copy.

DraftTour reads two files for this:

    collections.json              every library here: its name, what it holds, its licence, how many models and bytes
    <library>/library.json        the same for one library, and for each model its size and SHA-256

It takes a model only when the file has the size and SHA-256 that `library.json` says. To offer collections of your own, lay a folder out the same way and point DraftTour at it with `DRAFTTOUR_ASSETS`.

## Add a model

1. **Only what may be passed on.** A model goes in when its licence lets anyone use, change and pass it on, also commercially: CC0, CC BY, or your own work that you give away. Nothing bought, and nothing that belongs to a studio or a client.
2. **Light enough for a phone.** A `.glb` of 24 MB at most. Most models here have 7,000 triangles or fewer, none has more than 12,000, and each is under 2 MB.
3. **Let DraftTour make the entry.** Add the model in DraftTour's Library screen, then copy its three parts from your library folder to the library here: the entry in `library.json`, `models/<id>.glb` and `pictures/<id>.webp`.
4. **Say where it is from.** In its entry, fill `source` (its name where you got it), `link` (its page), `by` (who made it) and `licence` (the licence first, then anything that was changed).
5. **Check.** Run `python tools/check.py --write`. It checks every library and writes `CREDITS.md` and `collections.json` again. GitHub runs the same check on every pull request.

A new collection is a new folder with these parts and its own `LICENCE.md`. Its `library.json` starts with its `name`, a line `about` what it holds, and its `licence`. Its folder name is what plans write before the `/`, so it does not change later. Once it is on the main branch, DraftTour offers it: no new version of the app is needed.

**A published model stays as it is.** Plans name a model by its id, and DraftTour takes a file only when it has the checksum it knows. So a model here is not changed, renamed or removed: a better version is added under a new id. `python tools/check.py --since main` says when a change breaks this, and GitHub runs it on every pull request.

## Licences

- **Models and pictures:** each library says its own in its `LICENCE.md`. All of them are CC0 1.0.
- **The scripts in `tools`:** [MIT](tools/LICENSE).

## For AI agents

[.agents/skills/drafttour-assets/SKILL.md](.agents/skills/drafttour-assets/SKILL.md) tells an agent how to add and check models here.
