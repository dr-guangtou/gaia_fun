# Agent rules for gaia_fun

`gaia_fun` is a knowledge base for using Gaia Data Release 4 (DR4, released 2026-12) in
research, with special attention to extragalactic science. It is not tied to one project yet.
At the start of every session read `docs/SPEC.md`, `docs/lessons.md` and `docs/todo.md`.

## Sources and evidence

- The knowledge base rests on the official Gaia documentation (cosmos.esa.int/web/gaia,
  gea.esac.esa.int/archive/documentation) and the DR4 papers in A&A. Every factual statement on a
  page carries its source: a paper note with section and page, or an official URL.
- Keep three kinds of statement apart in the prose: what a paper or the documentation states,
  what we infer from it, and open questions. Mark our own advice as such (a `note` or `tip`
  callout), never as a Gaia statement.
- Copy numbers, column names and ADQL verbatim from the source. When a source contains an evident
  error (a typo in a query, a wrong schema), keep the corrected form and say what was changed.
- Never estimate a number that can be measured; when a page needs a number from the archive,
  query it and record the query.

## References

- Every DR4 paper has a note in `docs/references/papers/` (named `<first_author><year>_<topic>.md`,
  the first named author for Gaia Collaboration papers) and an entry in
  `references/gaia_dr4.bib` and the bibliography `docs/references/index.md`.
- Other works (DR3 papers, external catalogues, documentation chapters) are listed in
  `docs/references/index.md` with DOI or URL when a page cites them.
- The PDFs are not stored in the repository. The DR4 papers were read from the owner's local copy
  (`~/Dropbox/Mac (2)/Downloads/AA-GaiaDR4-paper/`, A&A manuscript identifiers `aaNNNNN-26.pdf`);
  the DOI is the permanent identifier.

## Documentation

- For science and technical HTML documentation, use note-style as defined in
  `docs/html_documentation_guide.md`. Its first implementation uses Sphinx, MyST Markdown, and
  customized Furo. Record the adopted guide version, publisher, and project-specific decisions in
  `docs/SPEC.md`. Build gate:
  `uv run --locked sphinx-build -E -W --keep-going -b html docs docs/_build/html`.
- Pages are notes: each opens with its question or purpose, explains Gaia jargon where it is first
  used (or links the glossary), and ends with its sources.
- Flowcharts are TikZ sources in `scripts/flowcharts/` with the shared `flowchart_style.tex`,
  rendered to PNG at 300 dpi in `figures/flowcharts/` by `scripts/build_flowcharts.py`. Every
  text element in a figure starts with a capital letter; no text touches another element.
- Write like a well-edited scientific paper: concise, evidence first, readability first. Give
  every number its meaning (what it measures, which way is better).

## Conventions

- English only. `snake_case` for all names, with complete words. No comments that restate names.
- Python through `uv` only (`uv sync --locked`, `uv run --locked ...`); Ruff through pre-commit.
- Never work on `main`. Each task gets a branch `task/<slug>` and ends in a pull request; do not
  merge without the owner's explicit permission.
- No large data in the repository: no PDFs, catalogues or archive downloads. Small tables
  (below 5 MB) that a page needs may go to `records/`.
- Record mistakes and their reasons in `docs/lessons.md`; track work in `docs/todo.md`.
- The shell may alias `cp` and `rm` to interactive or trash commands: use `/bin/cp`.
