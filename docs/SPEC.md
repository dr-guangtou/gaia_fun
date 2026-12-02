# Specification

This page is the source of truth for how the knowledge base is organized. Change it before
changing the architecture, and record the reason in the [lessons](lessons.md) or the
[to-do list](todo.md).

## Purpose and scope

`gaia_fun` collects what a researcher needs to use Gaia Data Release 4 (DR4) well: what the
release contains, how its data were made, how good they are, how to reach them, and what to
watch out for. It is general, not tied to one science project, but it pays special attention to
extragalactic topics: galaxies and quasars in the Gaia catalogues, the Local Group, star
clusters, and compact, marginally resolved sources such as ultra-compact dwarf galaxies and
distant globular clusters.

## Sources

| Kind | Where | How it is cited |
| --- | --- | --- |
| DR4 papers (27, A&A 2026) | Owner's local copy, `aaNNNNN-26.pdf`; DOI `10.1051/0004-6361/2026NNNNN` | A paper note in `docs/references/papers/` with section and page |
| Official Gaia pages | cosmos.esa.int/web/gaia, gea.esac.esa.int/archive | URL and date read |
| DR4 online documentation | gea.esac.esa.int/archive/documentation/GDR4 | Chapter and URL |
| Earlier releases and external works | Journals, VizieR, survey sites | DOI or URL in the bibliography |

The papers were read in full or in their product, validation and caveat sections by the author
of each note. Facts in topic pages point to the paper note or the URL that supports them.

## Repository layout

```text
gaia_fun/
  README.md, CLAUDE.md, AGENTS.md, LICENSE
  pyproject.toml, uv.lock            uv project; groups docs and dev
  .pre-commit-config.yaml            Ruff check and format
  references/gaia_dr4.bib            BibTeX of every DR4 paper read (DOI, local file name)
  records/                           small tables recorded from official pages (CSV, first line
                                     names the source URL and the retrieval date)
  scripts/fetch_dr4_table_list.py    records the archive table list (DR4 content page)
  scripts/fetch_dr4_datamodel_columns.py  records every column of the DR4 data model
  scripts/check_query_columns.py     checks the ADQL on the pages against that column record
  scripts/build_flowcharts.py        renders the TikZ flowcharts to PNG
  scripts/flowcharts/                TikZ sources; flowchart_style.tex is the shared style
  figures/flowcharts/                rendered flowcharts (PNG, 300 dpi)
  docs/                              the knowledge base (Sphinx + MyST + Furo, note-style)
    index.md, start_here.md, SPEC.md, glossary.md, lessons.md, todo.md
    release/                         overview, data products, data access, known issues
    core/                            astrometry, parallax zero point, photometry, spectroscopy,
                                     astrophysical parameters, variability, non-single stars,
                                     crowded fields, stellar samples
    extragalactic/                   galaxies, quasars and AGN, Local Group, clusters,
                                     extended and compact sources
    references/                      bibliography and one note per DR4 paper
```

## Page types

- **Topic pages** (`release/`, `core/`, `extragalactic/`) synthesize several sources around a
  question a user has ("which table holds galaxy morphologies, and how reliable are they?").
  They open with the question, give the answer and the evidence, list caveats and usage advice,
  and end with their sources.
- **Paper notes** (`references/papers/`) record one paper: citation, DOI, what it delivers, data
  products with exact table and column names, method, validation numbers, caveats, where to look
  in the paper, and errata or open questions. Facts carry section and page.
- **Flowcharts** show a pipeline or a decision path. Their TikZ source is cited in the caption.

## Conventions

- Table and column names are written in code font exactly as in the archive (`gaia_source`,
  `astrometric_excess_noise`). ADQL examples use the schema `gaiadr4` and the `postgresql`
  highlighter when they contain placeholders.
- Numbers keep the source's precision and units. A range or a number from a figure is labelled as
  read from a figure.
- Our advice, inferences and open questions are marked as such and kept apart from what a source
  states.

## Documentation profile

- Standard: note-style, version 0.6 (`docs/html_documentation_guide.md`, excluded from the build),
  implemented with Sphinx 9.1.1, MyST parser 5.2.0, Furo 2025.12.19 and Sphinx Design 0.8.0 from
  the note-style starter. Dark-first, English only.
- Build gate: `uv run --locked sphinx-build -E -W --keep-going -b html docs docs/_build/html`.
  Entrance: `docs/_build/html/index.html`.
- Search covers this book only.

## Figures

Flowcharts are TikZ sources with a shared style (Okabe–Ito colours), rendered to PNG at 300 dpi
by `scripts/build_flowcharts.py` (pdflatex and pdftoppm). A later paper can compile the same
sources to vector PDF. Data figures, when added, follow the owner's rules: publication quality,
LaTeX fonts, PNG, every text element starting with a capital letter, no text touching data.

## Data

No large data in the repository: no PDFs, catalogues or archive downloads. Archive queries that
a page needs are written in the page; small result tables (below 5 MB) may go to `records/`.
Each record is made by a script in `scripts/` that uses only the standard library, so it can be
rerun when the official pages change; generated tables on the pages are built from these records
rather than typed.
Where larger downloads should live will be decided with the owner when the first one is needed.
