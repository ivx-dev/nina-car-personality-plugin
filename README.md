# nina-car-personality-plugin

Nina's default personality for the car: her personality's rules as a car plugin. The image carries it, it can't be
removed, and the car's core accepts it only when it is built on the car's director (IVX-HMI §19, §19.1; subjects
s-3e1e6e3d and s-8e88dea6).

This plugin is not listed in Nina Live's marketplace, and shares no file with nina-personality-plugin, which stays
her personality at home. What the two share is their source: her rules in
[nina-narratives](https://github.com/nina-ai-dev/nina-narratives). The car's own marketplace is ivx-dev/ivx-plugins.

## What is here

| Path | What |
|---|---|
| `plugin.yaml` | The manifest, in the car's form: rules only. No module, no view, no system part |
| `domains/` | Her twelve members under the car's director: copies of nina-narratives `workspaces/car/domains` ([where each comes from](domains/SOURCES.md)) |
| `domains/ontology` | A link to nina-narratives `ontology/` beside this checkout. Her ontology is never copied |
| `domains/build/` | The image as built, shipped: a car has no compiler |
| `domains/image.golden` | The image's version, one line for each nina-narratives it is certified with |
| `certify.sh` | The certification, below |
| `scripts/built_on.py` | Is an image built on the car's director? Read from the image's content |
| `scripts/build_paths.py` | The shipped image's lock without the paths of the machine that built it |

## In the car her director is another

At home anybody's yes to a held question counts. In a car she tells people apart by their seat, so her director
takes her ontology without five of its rules and adds three units:

- **authority**: the role of whoever asks, and of whoever answers a question she holds, decides whether it goes on;
- **driving**: the car's state decides whether a question is shown or only said;
- **judging**: which classes of deeds are judged before her director (heating, cooling, climate, and every class
  under one of them). Her host does no deed of such a class while no package that judges it is loaded.

Her twelve members are the same as at home, file for file. An image of her personality built on the home's
director would run in a car without roles. `scripts/built_on.py` tells the two apart by what the image's director
has: every rule of the three units, and none of the five. What those rules are is read from nina-narratives, not
typed here.

That check catches a wrong build or a wrong plugin. It is no protection against somebody who writes the image:
the image's integrity is the platform's.

## Certifying

Check out nina-narratives beside this repository, at the commit `.github/workflows/certify.yml` pins, and build
`metisc` from metis-lang at the commit it pins. Then:

```sh
METISC=/absolute/path/to/metisc NINA_NARRATIVES=/absolute/path/to/nina-narratives ./certify.sh
```

It holds, in this order: every unit here is byte-equal with nina-narratives' and none is missing; her ontology is
a link; the image builds and is one of `image.golden`'s; it is built on the car's director; it is the image this
repository ships; the shipped lock names no machine's paths. Her rules themselves are run where they live, in
nina-narratives' own certification.

## Changing it

Nothing is changed here. A change to her rules is made in nina-narratives; then the units are copied again, the
image is rebuilt, and `image.golden`, the shipped build and the pin move together in one commit.

## Status

The rules are pinned at a commit of nina-narratives' main, where the roles' own work landed on 2026-12-23.
The manifest key the car's core reads for the rules is not settled yet.
