# Ducourant et al. 2026: surface brightness profiles of galaxies and quasar hosts

| Item | Value |
| --- | --- |
| Citation | Ducourant, C., Galluccio, L., Teixeira, R., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Surface brightness profiles of galaxies and the host galaxies of quasars |
| DOI | [10.1051/0004-6361/202661858](https://doi.org/10.1051/0004-6361/202661858) |
| Local copy | `aa61858-26.pdf`, 13 pages, accepted 2026-11-04 |
| Bibliography key | `ducourant2026_surface_brightness` |
| Topics | Galaxy morphology, quasar host galaxies, extended sources |
| Used on | [Galaxy and quasar-host morphology](../../extragalactic/galaxy_morphology.md), [Extended sources in Gaia](../../extragalactic/extended_sources.md) |

## What the paper delivers

The paper describes the pipeline of DPAC Coordination Unit 4 (CU4) that fits surface brightness
profiles to galaxies and to the host galaxies of quasars, using the one-dimensional Gaia
windows collected at many scan angles. It analyses the nominal mission, 5 August 2014 to
20 January 2020, about 450 million transits (Sect. 2.1, p. 2). It publishes profiles for
3 412 904 galaxies at low redshift (redshift distribution peaking at 0.12) and 167 880 quasar
host galaxies at $z<0.4$ (abstract, p. 1). The authors call it the first all-sky, space-based
catalogue of surface brightness profiles of galaxies and quasar hosts (abstract, p. 1).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `galaxy_candidates` | Sérsic, de Vaucouleurs and bulge-plus-disc parameters with flags `flags_sersic`, `flags_de_vaucouleurs`, `flags_combined` | Sect. 5, p. 7; Sect. 8, p. 10–11 |
| `qso_candidates` | Host-galaxy Sérsic parameters, `host_galaxy_detected`, `host_galaxy_flag` | Sect. 5, p. 8; Sect. 8, p. 11 |
| `galaxy_morphology_input_list` | The 6 622 629 galaxy candidates given to the pipeline | Sect. 3.1, p. 3 |
| `qso_morphology_input_list` | The 4 580 317 quasar candidates and the catalogue each came from | Sect. 3.2, p. 3–4 |

Both candidate tables gather the outputs of every DPAC module that classifies or analyses
extragalactic sources (profiles, variability, redshifts, classifications), so they contain many
more sources than this pipeline analysed (Sect. 6, p. 8; Sect. 8, p. 11).

Column names quoted in the paper: `radius_sersic`, `radius_de_vaucouleurs`,
`radius_disc_combined`, `ellipticity_sersic`, `ellipticity_de_vaucouleurs`,
`ellipticity_combined`, `host_galaxy_detected`, `host_galaxy_flag`, `catalogue_id` (in
`qso_catalogue_name`) (Appendix A, p. 13).

## Method

- **Input lists.** Galaxies: an unsupervised star–galaxy separation on Gaia DR3 and AllWISE
  (HDBSCAN clustering used to train a radial-basis-function support vector machine), keeping
  sources with galaxy score above 98% (Sect. 3.1, p. 3). Quasars: the union of AllWISE C75 and
  R90, DESI EDR, Gaia–unWISE, Milliquas 6.4–8.0, Quaia, VST ATLAS, a DESI EDR quasar selection and
  the 18 Gaia-CRF3 input catalogues (Sect. 3.2, p. 3). The quasar list is not clean: contaminants
  are galaxies scattered into the AGN selection regions and stars at low Galactic latitude
  (Sect. 3.2, p. 4).
- **Filtering.** At least 20 transits covering at least 80% of the source surface over scan
  angles. Quasars must also show spatial extension; the point-like ones are removed with
  $\mathrm{flux}_{SM} < 1.1\,\mathrm{flux}_{AF} + 150$ and
  $\sigma_{\mathrm{Pos},SM} < 15.8 - 7\,\sigma_{\mathrm{Pos},AF}$ (Eq. 1, Sect. 3.3, p. 4–5).
  The SM window collects 6.7 times the area of an AF window, so an extended source has more flux
  in SM than in AF (Sect. 3.3, p. 4).
- **Pre-treatment.** SM fluxes are put on the AF scale by subtracting constant offsets (quasars:
  1.91 and 3.02 e⁻ s⁻¹ before and after OBMT revolution 3750.5602; galaxies: 2.04 and
  3.13 e⁻ s⁻¹). Samples outside [−30, 10 000] e⁻ s⁻¹ (AF) and [−50, 10 000] e⁻ s⁻¹ (SM) are
  discarded. The nine AF windows of a transit are combined into a median-AF window for the first
  fitting phase only (Sect. 2.2–2.3, p. 2–3).
- **Models.** No PSF convolution (a single empirical PSF would cost a factor of about 100 in
  processing time). Quasars: exponential nucleus with fixed scale length $r_d = 32.65$ mas plus a
  Sérsic host. Galaxies: free Sérsic, de Vaucouleurs, and de Vaucouleurs bulge plus exponential
  disc (new in DR4), with a common axis ratio and position angle for bulge and disc
  (Sect. 4–4.1, p. 5–7; Fig. 7 caption, p. 9). $b_n = 1.9992\,n - 0.3271$, valid for
  $0.5<n<10$ (Sect. 4.1, p. 7). Search domains are in Table 1 (p. 8): $R_e$ from 30 to
  400 000 mas, Sérsic index 0.1–12.
- **Fit.** The windows are stacked by scan angle into sinograms (the Radon transform). Phase 1
  explores the parameters globally on two sinograms (median AF and SM) with 58.933 mas model
  pixels. Phase 2, new in DR4, refines locally with a Newton-type least-squares solution on ten
  sinograms (AF1–9 and SM) with 14.733 mas model pixels; the published errors are the diagonal of
  the covariance matrix; convergence typically takes fewer than 20 iterations (Sect. 4.2–4.3,
  p. 7).

## Results and comparison with DR3

- All 3 412 904 galaxies have a converged de Vaucouleurs fit; the free Sérsic fit converged for
  84% and the bulge-plus-disc fit for 78%. Of 350 108 quasar candidates analysed, 167 880 have a
  securely detected host (Sect. 6, p. 8).
- Sérsic indices peak at 3.5–4.0 for galaxies and now also for quasar hosts (the DR3 hosts, about
  16 000, peaked at 0.8). Effective radii peak near 1100 mas; axis ratios near 0.8 (Sect. 6, p. 8).
- For 168 000 galaxies and 9 000 hosts with SDSS DR18 spectroscopic redshifts and $n\approx4$,
  effective radii peak near 4 kpc and range from 1 to 10 kpc (Sect. 6, p. 8; Fig. 8, p. 10).
- 201 000 sources were analysed by both pipelines; only their shape parameters are comparable,
  and they agree (Sect. 6, p. 8).
- For about 10 000 common quasar hosts and about 600 000 common galaxies, DR3 and DR4 agree in
  axis ratio and position angle, and in the de Vaucouleurs fits. DR4 Sérsic indices, and hence
  radii, are smaller because the model pixel is four times smaller (Sect. 7.1, p. 8–9).
- DR4 has about three times as many hosts and galaxies as DR3 (Sect. 9, p. 11).

## Caveats

- The fits use data within a 2.5″ radius; for most sources this is less than one effective
  radius, so the fit constrains less than half of the light and, for extended sources, tends to
  describe the bulge rather than the whole galaxy (Sect. 7.2, p. 9–10).
- Position angles pile up near 90° for nearly round sources, a feature of the forward model
  (Sect. 6, p. 8; Sect. 7.2, p. 10).
- Without PSF convolution, effective radius and Sérsic index may be biased by PSF smearing,
  especially for sources with $R_e$ near Gaia's resolution of about 180 mas (Sect. 4, p. 5–6).
- The on-board video processing rejects most extended disc galaxies and favours compact,
  bulge-dominated systems; a change of on-board parameters at OBMT revolution 3750.56 (between
  data segments 2 and 3) cut the observation rate of extended sources sharply (Sect. 1–2.2,
  p. 2–3; Fig. 2).
- Galaxies show spurious parallaxes up to 30 mas and proper motions up to 100 mas yr⁻¹; quasars
  with resolved hosts up to 4 mas and about 15 mas yr⁻¹ (Sect. 3.4, p. 5).
- Galaxy magnitudes are about one magnitude fainter than those of the quasars because Gaia
  measures fluxes within its PSF (Sect. 3.4, p. 5).

## Where to look in the paper

- Fig. 1–3 (p. 2–4): the SM flux offsets and the drop in transits at OBMT revolution 3750.
- Fig. 4 (p. 4): sky distribution of both input lists.
- Fig. 5 (p. 5): SM versus AF flux and the extension cut.
- Fig. 6 (p. 6): magnitudes, colours, redshifts, astrometry and transit counts of the inputs.
- Fig. 7 (p. 9): distributions of all fitted parameters.
- Fig. 9–11 (p. 10–11): DR3 versus DR4 comparisons.
- Appendix A (p. 13): example ADQL queries.

## Errata and open questions

- Queries A.1.2 and A.1.3 name the schema `gaiadr3` although they describe DR4 results; the
  DR4 schema is presumably `gaiadr4` (Appendix A, p. 13).
- Query A.2.3 uses `flag_sersic`, while the text names the column `flags_sersic` (Sect. 5, p. 7;
  Appendix A, p. 13). Check the DR4 data model.
- Query A.1.3 returns 1 031 607 quasars with `host_galaxy_detected = 'false'` and
  `host_galaxy_flag < 6`, more than the 350 108 candidates the text says were analysed. The
  meaning of the flag values is in the DR4 documentation, chapter 13 (Ducourant et al. 2026,
  documentation), not in the paper.
