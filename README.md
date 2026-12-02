# gaia_fun

A knowledge base for using Gaia Data Release 4 (DR4, released 2 December 2026) in research, with
special attention to extragalactic science. The notes are written from the DR4 papers in A&A and
the official Gaia documentation; every fact cites its source.

## Read the notes

```bash
uv sync --locked
uv run --locked sphinx-build -E -W --keep-going -b html docs docs/_build/html
open docs/_build/html/index.html
```

## Layout

- `docs/`: the notes (Sphinx, MyST Markdown, Furo, note-style). Start with `docs/start_here.md`;
  the architecture is in `docs/SPEC.md`.
- `references/gaia_dr4.bib`: BibTeX of the DR4 papers read.
- `records/`: small tables recorded from official pages, with the scripts that made them.
- `scripts/`: the table-list recorder and the TikZ flowchart builder.
- `figures/flowcharts/`: rendered flowcharts.

Rules for agents and contributors are in `CLAUDE.md` and `AGENTS.md`.
