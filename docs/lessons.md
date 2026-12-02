# Lessons

Mistakes, surprises and the reasons behind decisions. Review this page at the start of every
session.

## Reading the DR4 papers (2026-12-02)

- **Text extraction turns the arcsecond sign into "00".** `pdftotext` renders a double prime
  (″) as `00`, so "effective radii below 2″" reads as "below 200" and "a 2.5″ radius" as
  "2.5 00". Check every angular size against the PDF before copying it.
- **Example queries in papers can carry typos.** Two of the DR4 morphology queries name the
  `gaiadr3` schema and one uses `flag_sersic` where the text says `flags_sersic`. Check column
  names against the DR4 data model before relying on a query from a paper.
- **The DR4 papers are long.** The 27 papers hold about 564 000 words. They were read by topic in
  parallel (one reader per group of related papers), each writing a structured note with section
  and page for every fact; the topic pages were then written from those notes and spot-checked
  against the papers.

## Reading the official pages (2026-12-02)

- **Count, do not guess, even for a page summary.** The first draft of the known-issues page
  said 42 entries; counting the headings and the "Published:" lines gave 35. Any number in a
  summary sentence needs the same check as a number in a table.
- **Summaries of fetched pages need checking against the page.** Numbers returned by a web-fetch
  summary were wrong more than once; every number on these pages was read again from the page
  itself in the browser.
- **The official pages contain typos too.** The DR4 documentation prints the purer-sample queries
  with typographic quotes; a known-issue query uses the pre-release schema `user_dr4rc3`; a
  DataLink example has `ID=ID=`; a paper uses the placeholder schema `GACSDR4TABLE`. The pages
  keep the corrected form and say what was changed.
- **DR3 `source_id` is not a DR4 key, but mostly is.** An early draft said identifiers were not
  inherited from DR3. The `dr3_neighbourhood` data model says most objects keep their identifier
  and merges, splits and deletions change the rest. Read the data model before summarising.
- **The archive magnitudes are not on the official DR4 system.** Documentation Sect. 5.4.2.3 gives
  offsets of +0.0036 (G) and +0.0060 (BP) mag; this is not in the known-issues list, so reading
  only that list would have missed it.
- **"Selected" and "featured" differ in the candidate tables.** The module tables count both: the
  sources a module selected, and the rows that carry its results. Mixing them caused an apparent
  contradiction in the surface-brightness counts.
- **No `phot_bp_rp_excess_factor` in DR4.** DR3 recipes that cut on the excess factor must be
  rewritten with the flux ratio computed from the mean fluxes.

## Using the archive (2026-12-02)

- **The anonymous TAP queue is shared.** On release day every anonymous query failed with HTTP 429
  because the queue of 50 jobs is shared by all anonymous users. Register an account; the
  queries this knowledge base still needs are listed on the pages as open questions.

## Checking names against the data model (2026-12-02)

- **Record the data model, then check every name automatically.** Comparing the backticked names
  and the ADQL on all pages with `records/dr4_datamodel_columns.csv` found errors that reading had
  missed: `duplicated_source` used in a `gaia_source` query (it exists only in
  `all_source_astrometry`), the DR3 name `nss_solution_type` (DR4: `solution_type`), the table
  `onboard_detections_af_xp` (DR4: `onboard_detection_af_xp`), and paper spellings such as
  `phot_g_nobs_common_xp` (DR4: `phot_g_n_obs_common_xp`). Rerun the check after editing a query.
