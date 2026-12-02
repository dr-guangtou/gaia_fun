# Start here

This page says what the knowledge base is for, how it is organized, and which route through it
suits a few common questions.

## What this is

A set of notes on Gaia Data Release 4 (DR4), written from the 27 DR4 papers published in A&A and
the official Gaia documentation. Each topic page answers a practical question and cites its
sources; each [paper note](references/index.md) records one paper with section and page numbers,
so any statement can be traced back. Advice that is ours rather than Gaia's is marked as such.

## How it is organized

| Section | Answers |
| --- | --- |
| [Release](release/index.md) | What is in DR4, what is new since DR3, how to get the data, what is known to be wrong |
| [Core data](core/index.md) | How the astrometry, spectra, astrophysical parameters, variability and binary solutions were made, how good they are, and which quality cuts to use |
| [Extragalactic](extragalactic/index.md) | Which Gaia products concern galaxies, quasars, AGN, the Local Group and star clusters; how extended and compact sources behave in Gaia |
| [References](references/index.md) | The bibliography and one note per DR4 paper |
| [Glossary](glossary.md) | Gaia terms: AF, SM, AL, AC, RUWE, IPD, OBMT, DPAC units and others |

## Routes for common questions

- **"Does Gaia DR4 give me anything on galaxies?"** Read [Extragalactic overview](extragalactic/index.md),
  then [galaxy and quasar candidates](extragalactic/galaxy_quasar_candidates.md) and
  [galaxy morphology](extragalactic/galaxy_morphology.md).
- **"I select compact objects (ultra-compact dwarfs, globular clusters) by their Gaia
  astrometric or photometric excess."** Read [extended and compact sources](extragalactic/extended_sources.md),
  then [astrometry](core/astrometry.md) for the definitions of the quality indicators.
- **"I need clean stellar parallaxes or proper motions."** Read [astrometry](core/astrometry.md)
  and [parallax zero point](core/parallax_zero_point.md).
- **"I work on the Magellanic Clouds, M31 or M33."** Read [Local Group](extragalactic/local_group.md)
  and [crowded fields](core/crowded_fields.md).
- **"What changed since DR3 and what should I re-check?"** Read [release overview](release/overview.md).

## Building the pages

```sh
uv sync --locked
uv run --locked sphinx-build -E -W --keep-going -b html docs docs/_build/html
open docs/_build/html/index.html
```

Flowcharts are rebuilt from their TikZ sources with
`uv run --locked python scripts/build_flowcharts.py` (needs pdflatex and pdftoppm).

## Rules for adding to it

The rules are in `CLAUDE.md` and the [specification](SPEC.md). In short: every fact carries its
source; numbers, column names and queries are copied verbatim; a new DR4 paper gets a note and a
BibTeX entry; mistakes and surprises go to [lessons](lessons.md).
