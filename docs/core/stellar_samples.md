# Stellar samples and benchmark catalogues

This page answers one question: which curated stellar samples and benchmark catalogues come with Gaia DR4 (the nearest stars, the brightest stars, ultracool dwarfs and the bottom of the main sequence, the mass–luminosity sample, and the clean GSP-Spec samples), and what selection, completeness and contamination should a user expect? It is written for researchers who want a ready-made stellar sample or a benchmark to test their own selection against, including extragalactic users who need to know what such samples can and cannot tell them about stellar contaminants.

## In short

- The Gaia Bottom of the Main Sequence (GBMS) catalogue, table `gbms`, has 89,284,316 non-white-dwarf sources with $M_G>9.5$ mag; the flag `abridged` selects the higher-quality 37,866,930 and the flag `clean` selects 21,328,437 ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2.1–2.3, p. 3–7).
- GBMS completeness against external catalogues is 70% (LAMOST M dwarfs) to 99% (nearest-star catalogue GCNS) for the full catalogue, lower for the abridged one ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2.4.2, p. 7–8). The selection function is released as `gbms_selection_function` (Sect. 3, p. 9).
- The nearest-star dynamics catalogue has 1074 rows: three models for each of 358 sources, 351 of them closer than 10 pc ([Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Sect. 3.6, p. 8).
- The 49 brightest stars, with $G\le1.75$, have separate astrometry in `bright_source_astrometry`; they are absent from `gaia_source` ([Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 5, p. 6; Sect. 6.3, p. 7–8).
- The mass–luminosity sample has 637 stars with dynamical masses from about 30 $M_\mathrm{Jup}$ to 2 $M_\odot$ ([Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), abstract, p. 1).
- GSP-Spec provides atmospheric parameters for 35,450,353 sources; the recommended clean sample keeps stars whose first 12 parameter flags are zero, about 3.2 million stars (9%) ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 5.3, p. 11).
- None of these samples is complete or clean by construction: each paper recommends additional cuts, and GBMS in particular still contains sources with extreme colours.
- For extragalactic users: "UCD" in these papers means ultracool dwarfs, not ultra-compact dwarf galaxies (see the dedicated section below).

## What is in the release

| Sample | Archive table or product | Size | Source |
| --- | --- | --- | --- |
| Bottom of the main sequence | `gbms`, `gbms_multiples`, `gbms_selection_function` | 89,284,316 sources (full), 37,866,930 (`abridged`) | [Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2, p. 2–4; Data availability, p. 24 |
| Ultracool dwarfs with new astrometry | `extra_recovered`, `extra_recalculated` (CDS) | 4215 objects with $M_G>16$, including 326 additions; 61 with new solutions | Sect. 8.1–8.3, p. 19–22; App. D, p. 34 |
| Nearest stars | Nearest Stars Dynamics (NSD) catalogue, archive table name not stated | 1074 rows, 358 sources | [Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Sect. 3.6, p. 8 |
| Brightest stars | `bright_source_astrometry`, `bright_source_epoch_astrometry` | 49 stars | [Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 6.3–6.4, p. 7–8 |
| Mass–luminosity sample | `nss_masses`, `resolved_pair_orbit`, Table 2 at CDS | 637 stars (224 `AstroSpectroSB2` systems, 93 resolved pairs, 2 triples, one further pair in the final sample) | [Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 2–4, p. 2–14 |
| GSP-Spec | `ap_rvs`, `ap_rvs_epoch`, `ap_chem` | 35,450,353 sources; 3,267,383 with at least one abundance | [Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 2.1, p. 2–3; Sect. 4.1, p. 8 |

Official row counts for related tables (from the [DR4 data page](https://www.cosmos.esa.int/web/gaia/dr4)): `bright_source_astrometry` 49, `nss_masses` 4,323,300, `nss_resolved_pair` 22,829,105.

### Bottom of the main sequence

GBMS starts from about 530 million `gaia_source` rows with $G+5\log(\varpi/1000)+5>8$ mag, computes $M_G$ from the median of the Bailer-Jones et al. 2021 distance posterior, removes white dwarfs with a 21-component Gaussian mixture, and keeps $M_G>9.5$ mag ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2.1, p. 2–3). The abridged version requires at least ten valid BP or RP observations, a random-forest astrometric quality index $p>0.05$, `unreliable_astrometry` false or null, and `astrometry_origin` different from `gaia_source_environment` (Sect. 2.2, p. 3–4).

| Column or flag | Meaning | Source |
| --- | --- | --- |
| `mg_r_med_geo` | $M_G$ from the median distance posterior, extinction ignored | Sect. 2.1, p. 2; App. A, p. 31 |
| `abridged` | Boolean, the 37,866,930-source subset | Sect. 2.2, p. 4 |
| `clean` | Boolean, 21,328,437 sources (56% of the abridged catalogue) | Sect. 2.3.5, p. 7 |
| `inconsistent_ap` | Flags sources whose `teff` or `logg` is outside 4000 K or 4.5 dex; 2,135,282 in the full catalogue | Sect. 2.2, p. 4 |
| `scan_angle_spurious` | Fails any of four scan-angle spurious-signal thresholds | Sect. 2.3.5, p. 7 |
| `from_nss` | 89,872 NSS sources whose astrometry is missing in `gaia_source` | Sect. 2.1, p. 2 |
| `corrected_excess_flux`, `corrected_excess_flux_sigma` | Excess-flux factor $C^*$ and its reference scatter | Sect. 2.3.3, p. 6 |

### Nearest and brightest stars

The nearest-star catalogue fits linear motion, acceleration and jerk models (`model_type` = `lin`, `acc`, `jrk`) to epoch astrometry and includes the bias correction in its `parallax` column; the parallaxes in the astrometric tables do not ([Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Sect. 3.6–3.7, p. 8). The brightest stars were observed in a special mode ("VO sync"): of the 49 stars, 20 have six-parameter solutions and 29 have position-only, two-parameter solutions ([Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 6.3, p. 7–8).

### Mass–luminosity sample

The relation uses `AstroSpectroSB2` systems within 70 pc as the fiducial sample, with cuts on goodness of fit (gof below 20) and signal-to-noise ratios above 10 on the semi-amplitude and mass functions ([Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 2.1, p. 3; Sect. 4, p. 11). Resolved-pair orbits are published in `resolved_pair_orbit`: 480 well-converged solutions, about 100 pairs with well-constrained masses and 381 rough solutions with a mass ratio better than 10% (Sect. 3.4, p. 7; Sect. 5, p. 13).

### GSP-Spec samples

Three nested quality samples are defined on calibrated values: General (GS) 32,130,497, Medium Quality (MQ) 9,503,176 and High Quality (HQ) 4,674,293 stars ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 4.1, p. 6–7; App. D, p. 17, 20). For the detailed spectroscopic products see [Spectroscopy](spectroscopy.md) and [Astrophysical parameters](astrophysical_parameters.md).

## How good are the samples

| Sample | Completeness or accuracy | Source |
| --- | --- | --- |
| GBMS against LAMOST M dwarfs (M3 V or later, 196,580) | 70% in the full catalogue | [Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2.4.2, p. 7 |
| GBMS against APOGEE dwarfs (7,936) | 85.4% full, 81.5% abridged | Sect. 2.4.2, p. 7–8 |
| GBMS against GCNS ($M_G\ge9.5$, 197,129) | 99% full, 95% abridged | Sect. 2.4.2, p. 8 |
| GBMS luminosity function | Agrees with GCNS within 100 pc; deficit at the bright end from the astrometric-quality cut | Sect. 4, p. 9 |
| NSD against the astrometric tables (333 common stars) | Median differences 0.4σ in parallax, 1.2σ in position, 2.2σ in proper motion | [Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Sect. 3.7, p. 8 |
| Brightest stars | Positional uncertainty below 5 mas for 30 of 49; 1 mas or better for five | [Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), abstract, p. 1; Sect. 8, p. 10 |
| Mass–luminosity masses | Median precision 8% (AstroSpectroSB2) and 3% (resolved pairs) | [Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 5, p. 13 |
| GSP-Spec after calibration | $\|\Delta T_\mathrm{eff}\|\approx50$ K, $\|\Delta\log g\|\approx0.12$ dex, $\|\Delta[\mathrm{M/H}]\|\approx\Delta[\alpha/\mathrm{Fe}]\approx0.05$ dex against the literature | [Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 6, p. 11 |

The Gaia Universe Model test in the GBMS paper gives the expected contamination before cuts: of 205 million simulated sources selected with $M_G>9.5$ from $1/\varpi$, 23.7% truly satisfy it and about 74% are Milky Way stars with true $M_G<9.5$ that pass through measurement errors or extinction ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2.4.1, p. 7). GBMS uses distance posteriors and the quality index to reduce this.

Completeness of the brightest stars: of the 230 brightest stars, 39 are absent from both `gaia_source` and `all_source_astrometry`; 37 of them are in the special-mode set, and $\alpha$ Cen A and B are missing altogether ([Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 9, p. 12; [Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Sect. 2, p. 1–2).

## UCD means ultracool dwarf here

:::{warning}
In the Gaia DR4 papers cited on this page "UCD" means ultracool dwarf (late-M, L, T and Y dwarfs and brown dwarfs), and "ESP-UCD" is the Apsis module for ultracool dwarfs ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 1, p. 2; Sect. 4.1, p. 10). It has nothing to do with ultra-compact dwarf galaxies. The paper never mentions ultra-compact dwarf galaxies or searches for compact extragalactic objects.
:::

Statements in the GBMS paper that matter for faint red point sources (details on the [extended and compact sources](../extragalactic/extended_sources.md) page):

- Ultracool dwarfs "emit most of their radiation at near-infrared wavelengths, and lie close to or below the optical detection limit of Gaia" (Sect. 8, p. 19). Of the known L0 and later dwarfs, 61 have only two-parameter DR4 solutions, so they have no parallax or proper motion in `gaia_source` (Sect. 8.1, p. 19–20).
- Their BP fluxes have low signal-to-noise ratio, which scatters the colour index (Sect. 2.1, p. 3).
- The abridged catalogue still contains extreme colours up to $G_\mathrm{BP}-G_\mathrm{RP}\approx15$ mag, mostly from sources with `phot_proc_flag` = 000100 and `ipd_frac_multi_peak` above 20 (Sect. 2.2, p. 4; App. B, p. 31).
- A vertical strip of contaminants at $G_\mathrm{BP}-G_\mathrm{RP}\approx1.5$–2 mag, with high parallax signal-to-noise ratio, comes from sources whose astrometry is from `gaia_source_environment`; they were excluded from the abridged catalogue (Sect. 2.2, p. 4; App. B, p. 31).
- In the simulation, 2.5% of the contaminants in an $M_G>9.5$ selection are extragalactic sources, asteroids and other classes (Sect. 2.4.1, p. 7).
- The full catalogue shows spurious overdensities at the Magellanic Clouds and the Galactic centre caused by poor-quality astrometry (Sect. 2.2, p. 4).
- A fast-moving L7pec dwarf is split over four `source_id` entries, only one of which is in `gaia_source` with a two-parameter solution (Sect. 8.3, p. 21–22).

:::{note}
Our inference: a faint red source with no parallax and no proper motion in `gaia_source` can be a two-parameter ultracool dwarf and not a compact galaxy. A source that passes `clean` with a reliable parallax is very probably a Galactic star, but absence from `gbms` proves nothing, because completeness is only 70% to 99%.
:::

## Caveats

- Even the abridged GBMS catalogue "still contains a fraction of sources that do not belong to the bottom of the main sequence" ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2.2, p. 5). The excess-flux filter "is not of general applicability": a $3\sigma$ cut would remove 22% of GCNS sources (Sect. 2.3.3, p. 6).
- About 3 million NSS sources lack parallax and proper motion in `gaia_source`; GBMS adds 89,872 of them as `from_nss` but its published counts exclude them (Sect. 2.1, p. 2; [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- Gaia rotation periods used in the GBMS activity study are dominated by periods under about 10 d (Sect. 5.3, p. 13). Wide-binary fractions exceed literature values, probably because of unbound pairs and contamination (Sect. 9, p. 24).
- The nearest-star exoplanet candidates are preliminary: circular orbits only, and a predicted false-positive rate of about 50% for M-dwarf planets ([Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Sect. 5.1, p. 16; Sect. 5.5, p. 19). Stars with $G<6$ show crosstalk between orbit and parallax wobble (Sect. 5.1, p. 15).
- The brightest-star images are saturated, the point spread function bias is probably dominated by saturation, and the pipeline cannot separate two stars in one mosaic ([Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 6.2, p. 7; Sect. 7.1, p. 8–9). Most special-mode data were taken after the DR4 interval, so DR5 should supersede them (abstract, p. 1).
- Apsis parameters are unreliable for SB2 systems and for pairs closer than 2 arcsec, and gof is not comparable between resolved-pair solutions and well-behaved ones ([Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 3.2, p. 7; Sect. 4, p. 12).
- GSP-Spec: cool M stars suffer from TiO degeneracy below about 4000 K, abundances are unreliable at high `vbroad`, and the thick-disc and halo stars are mostly lost in MQ and HQ ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 2.1–2.2, p. 2–3; Sect. 4.1, p. 7).

## Recommended practice

For GSP-Spec, the authors recommend a preliminary flag selection and then case-specific cuts. In their words: "we recommend starting with a preliminary selection of stars whose first 12 parameter flags are zero (i.e. flags from 0 to 11 in Table F.4)" ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 5.3, p. 11). They also say that calibration is always required and that `XUpLim` and `XUncer` should be at most 1 for abundances. The General Sample query from the paper (App. D, p. 20):

```sql
select source_id from gaiadr4.ap_rvs
where (mh_gspspec_calib<=0.75) AND
((logg_gspspec_calib>=3.6) OR
(teff_gspspec_calib>=4150) OR
((logg_gspspec_calib<= 2.4) AND
(teff_gspspec_calib>=3800 )))
```

For GBMS, the `clean` flag is defined in the paper (Sect. 2.3.5, p. 7) as `abridged` true and:

```text
p > 0.3
inconsistentAP = false
mg_r_med_geo > 17.5 mag or |C*| < 3 * sigma_C*
mg_r_med_geo > 17.5 mag or dens_wd < 1e-5 mag^-3
```

The authors also suggest removing `phot_proc_flag` = 000100 sources with $p>0.2$ to reduce overdensities towards the Galactic centre and disc (Sect. 2.3.5, p. 7).

:::{tip}
Our suggestion: use `clean` when you need a low-contamination stellar sample and the abridged flag when completeness matters. As a first selection for a stellar-contaminant model in a compact-source search, take the abridged flag with the scan-angle flag `scan_angle_spurious` false, then check what fraction of your candidates also appears in `gbms`. We have not tested this recipe.
:::

## Open questions

- The archive table name of the nearest-star catalogue and the exact fields of `bright_source_astrometry` are not given in the papers ([Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Table A.5; [Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 10, p. 12).
- The `gbms` column names for the distance percentiles and the random-forest index $p$ are not stated, and the flag appears as `inconsistent_ap`, `inconsistent_aps` and `inconsistentAP` in the GBMS paper (Sect. 2.2, p. 4; App. A, p. 31; Sect. 2.3.5, p. 7).
- The archive column that holds the GSP-Spec flag string is not named in the paper ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Table F.4, p. 23).
- GSP-Spec source counts differ across the paper (35,450,353, "almost 35.75 million", "~35.8 million"; Sect. 2.1, p. 3; Sect. 4.1, p. 6; Sect. 5.3, p. 11).
- No paper quantifies the contamination of faint, red point-source samples by ultracool dwarfs for extragalactic searches.

## Sources

- [Sarro et al. 2026: the bottom of the main sequence](../references/papers/sarro2026_ultracool_dwarfs.md)
- [Palicio et al. 2026: GSP-Spec](../references/papers/palicio2026_gsp_spec.md)
- [Kervella et al. 2026: dynamics of the nearest stars](../references/papers/kervella2026_nearest_stars.md)
- [Delgado et al. 2026: astrometry of the brightest stars](../references/papers/delgado2026_brightest_stars.md)
- [Babusiaux et al. 2026: mass-luminosity relation](../references/papers/babusiaux2026_mass_luminosity.md)
- [Gaia DR4 data page](https://www.cosmos.esa.int/web/gaia/dr4) and [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)
- Related pages: [Spectroscopy](spectroscopy.md), [Astrophysical parameters](astrophysical_parameters.md), [Non-single stars](non_single_stars.md), [Extended and compact sources](../extragalactic/extended_sources.md)
