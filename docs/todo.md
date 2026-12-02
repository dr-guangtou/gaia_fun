# To do

Work items in order. A review section is added when a phase is complete.

## Phase A: the DR4 knowledge base (branch `task/dr4-knowledge-base`)

- [x] Repository set-up: note-style starter, uv environment, agent rules, specification.
- [x] Text of the 27 DR4 papers extracted; reading split by topic.
- [x] TikZ flowchart style and build script; surface brightness pipeline flowchart.
- [x] Paper notes for all 27 papers.
- [x] Release overview, data products, data access and known-issues pages from the official site.
- [x] Core pages: astrometry, parallax zero point, photometry, spectroscopy, astrophysical
      parameters, variability, non-single stars, crowded fields, stellar samples.
- [x] Extragalactic pages: galaxy and quasar candidates, galaxy morphology, variable AGN, Local
      Group, star clusters, extended and compact sources.
- [x] Flowcharts: surface-brightness pipeline, extragalactic table selection.
- [ ] Flowchart of the DR4 data flow (from the pipelines to the consolidated `gaia_source`).
- [x] Glossary and bibliography.
- [x] Fresh `-E -W` build; browser check of theme, navigation, math and figures.
- [x] Records: archive table list and data model column list, with the scripts that make them.

## Later

- [ ] Verify column names and row counts of the extragalactic tables against the archive
      (`gaiadr4` schema) with small ADQL queries; record the queries.
      The anonymous queue was full on release day (HTTP 429); use a registered account. First
      query: `SELECT in_crf4, COUNT(*) FROM gaiadr4.gaia_crf4 GROUP BY in_crf4`.
- [ ] Add volume and article numbers to `references/gaia_dr4.bib` when the papers are published.
- [ ] Add the DR4 papers that are not in the local folder (see the bibliography's list).
- [ ] Re-read the known-issues page and the paper list periodically; both change after the release.
- [ ] Read the DR4 Content and properties paper, the catalogue validation paper and the source
      environment paper when they can be downloaded; they are cited but not held locally.

## Review of phase A (2026-12-02)

- Done: 27 paper notes, 4 release pages, 9 core pages, 6 extragalactic pages, glossary,
  bibliography, two records with their scripts, two flowcharts. The strict build passes.
- Verified directly on the official pages: release numbers, table list, archive limits and
  DataLink parameters, known issues, photometric zero points, data model columns.
- Not verified: the paper-derived ADQL queries were not run (archive queue full); column names
  in them were checked against the recorded data model instead.
- Corrections made while writing are recorded in [lessons](lessons.md).
