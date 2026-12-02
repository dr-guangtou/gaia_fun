# Variability

This page answers four questions: which variability products Gaia DR4 contains, how variability was detected and classified, how pure the classes are, and which spurious signals a user should filter. It is written for researchers who want to use the `vari_*` tables, including extragalactic users who meet variable sources as AGN, galaxies or contaminants.

## In short

- DR4 has 15 `vari_*` tables, from `vari_summary` (403,061,676 rows) down to `vari_pms_oscillator` (323 rows); the full list with row counts is in the table below ([DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4)).
- Detection is done by a general variability detection (GVD) module that scores about 2 billion sources, flags 291 million as `VARIABLE` and 112 million as `POSSIBLE` in `phot_variable_flag`, and publishes classifier features in `vari_gvd_classifier_feature` ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4, p. 6–7).
- The score `phot_variable_score` is uncalibrated; the thresholds are 0.5 for `VARIABLE` (plus lower-score sources added by specialised modules) and 0.045 for `POSSIBLE` ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4, p. 7).
- Spurious variability from the scanning law is kept on purpose. 40.9 million (16.2%) of the 252,327,141 `VARIABLE` sources with at least 10 field-of-view transits have dominant periods at scanning-law frequencies, and a low false-alarm probability gives no protection ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The filter is the `spurious_signal` table (1,984,198,752 rows): cut on `phot_g_corr_ipd` and `phot_g_corr_exf`, typically with an upper limit between 0.5 and 0.8 ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 2, p. 3).
- Extended sources are the most affected: the best class `GALAXY` is the third-largest class among `VARIABLE` sources with a strong spurious signal ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Table 5, Sect. 4.4, p. 11).
- Class purity is class-specific and mostly reported by the specialised papers, from 21.3 per cent contamination for symbiotic stars to more than 97 per cent completeness for the main Cepheid types (see the section on quality).
- For variable AGN use the dedicated catalogue `vari_agn` (1,966,371 rows); see [Variable AGN](../extragalactic/variable_agn.md).

## What is in the release

DR4 covers 25 July 2014 to 20 January 2020, 66 months ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 1, p. 2). The variability tables below carry the results of the GVD module, the supervised classification and the specific object studies (SOS).

Row counts from the DR4 content page (only `vari_summary`, `vari_agn` and `vari_cepheid` were checked directly by us; the others were read from the page by a web reader):

| Table | Rows | Content | Paper note |
| --- | --- | --- | --- |
| `vari_summary` | 403,061,676 | Per-source variability statistics (for example `trimmed_range_mag_g_fov`, `std_dev_over_rms_err_mag_g_fov`) | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md) |
| `vari_classifier_result` | 315,099,329 | Supervised classification: `classifier_best_class_name`, per-class probabilities, `Ovr` and `OvrCv` entries | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), [Merc et al. 2026](../references/papers/merc2026_symbiotic_stars.md) |
| `vari_rotation_modulation` | 18,237,848 | Rotation periods, magnetic-cycle and radial-velocity periods, activity indices | [Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md) |
| `vari_short_timescale` | 8,386,659 | Short-timescale variables | not covered by our notes |
| `vari_long_period_variable` | 4,437,454 | Long-period variables | not covered by our notes |
| `vari_eclipsing_binary` | 2,392,500 | Eclipsing binaries | not covered by our notes |
| `vari_agn` | 1,966,371 | Variable AGN | [Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md) |
| `vari_rrlyrae` | 246,380 | RR Lyrae stars | companion paper, not in our notes |
| `vari_yso` | 218,341 | Young stellar objects: morphology, timescale, colour slope | [Audard et al. 2026](../references/papers/audard2026_young_stellar_objects.md) |
| `vari_flaring_star` | 89,355 | Flaring stars | [Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md) |
| `vari_cepheid` | 19,339 | Cepheids of all types | [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md) |
| `vari_compact_companion` | 6,224 | Compact companions | not covered by our notes |
| `vari_microlensing` | 1,360 | Microlensing events | not covered by our notes |
| `vari_planetary_transit` | 1,007 | Transit candidates | [Binnenfeld et al. 2026](../references/papers/binnenfeld2026_transiting_planets.md) |
| `vari_pms_oscillator` | 323 | Pre-main-sequence oscillators | not covered by our notes |

Other tables used on this page:

| Table | Content | Source |
| --- | --- | --- |
| `all_source_flags` (2,793,009,568 rows) | `phot_variable_score`, `phot_variable_flag`, `phot_variable_best_class` | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4, p. 6–7 |
| `vari_gvd_classifier_feature` | New in DR4: classifier features, `is_primary`, `gvd_probability` for the VARIABLE and POSSIBLE sources | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4, p. 7 |
| `spurious_signal` (1,984,198,752 rows) | `phot_g_corr_ipd`, `phot_g_corr_exf`, `phot_g_n_obs_common_xp` | [DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4) |

:::{note}
Our inference: the paper reports 18,295,881 sources in the magnetic-activity catalogue ([Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 5, p. 19), while the content page gives 18,237,848 rows for `vari_rotation_modulation`. The difference may be a late change; it is unresolved.
:::

## How variability was detected and classified

### General variability detection

The GVD module works on the per-field-of-view (FoV) and per-CCD G epoch photometry and the integrated $G_{BP}$ and $G_{RP}$ photometry, and needs at least five clean G transits ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 1, p. 2). The method has four steps ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 3, p. 3–6):

- Metrics such as the reduced $\chi^2$, Stetson index, Abbe value, skewness, kurtosis and interquartile range are turned into empirical p-values in 0.1 mag bins, because theoretical distributions fail owing to unmodelled systematics.
- Photometric Primary sources (nominal pipeline) and Secondary sources (special treatment) get separate XGBoost classifiers with 23 and 19 features. Their training contamination is 0.60 and 3.05 per cent, and the F1-scores are 0.994 and 0.968.
- The training set draws variable sources from the supervised-classification training set, including galaxies, and non-variable sources from magnitude-matched random samples.
- Quasar-specific features (`log_qso_var`, `non_qso_prob`) are part of the feature set.

DR3 defined non-variable sources as the 75 per cent least variable stars per 0.1 mag; DR4 uses the empirical p-values, separate Primary and Secondary classifiers and publishes the features ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 1, p. 2; Sect. 5, p. 12).

| `phot_variable_flag` | Rule | Sources (million) |
| --- | --- | --- |
| `VARIABLE` | `phot_variable_score` at least 0.5, plus 12.96 million flagged by specialised modules at lower scores | 291 |
| `POSSIBLE` | 0.045 $\leq$ score $<$ 0.5 | 112 |
| `NON_VARIABLE` | score $<$ 0.045 | 1549 |
| `NOT_AVAILABLE` | fewer than five clean G transits | 841 |

Source: [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4, p. 7. About 15 per cent of the roughly 2 billion scored sources are `VARIABLE`.

### Classification and specific object studies

The supervised classification uses one-versus-rest (`Ovr`) and multiclass classifiers for 48 classes and class groups, with cross-validated (`OvrCv`) probabilities for training sources ([Binnenfeld et al. 2026](../references/papers/binnenfeld2026_transiting_planets.md), Sect. 2.1, p. 3; [Audard et al. 2026](../references/papers/audard2026_young_stellar_objects.md), Sect. 2.1, p. 3–4). Specialised SOS modules then process selected classes: Cepheids and RR Lyrae, AGN, rotation and flares, YSOs and planetary transits. Some classes, such as symbiotic stars, have no SOS and rely on the classifier plus manual validation ([Merc et al. 2026](../references/papers/merc2026_symbiotic_stars.md), Sect. 3, p. 3).

## How good are the classes

There is no single purity figure. The numbers published so far are:

| Product | Measure | Value | Source |
| --- | --- | --- | --- |
| GVD, Primary and Secondary | Training contamination | 0.60 and 3.05 per cent | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 3.3, p. 6 |
| GVD vs literature (about 14 million sources) | Fraction flagged `VARIABLE` | 0.85 | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Table 2, p. 11 |
| Literature constant stars | Flagged `POSSIBLE` or `VARIABLE` | about 100 thousand of 875 thousand | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.4, p. 10–11 |
| Cepheids | Completeness against OGLE-IV | 90.7 (Milky Way), 96.0 (LMC), 94.9 per cent (SMC) | [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 6.1.1, p. 18 |
| Cepheids | Completeness for main DCEP sub-types | above 97 per cent | [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 6.1.3, p. 19 |
| Symbiotic stars | Contamination (lower limit) and recovery | 21.3 and 70.0 per cent | [Merc et al. 2026](../references/papers/merc2026_symbiotic_stars.md), Sect. 5, p. 8 |
| Rotation periods | Agreement with literature (Gold, Silver, Bronze) | about 69, 56, 50 per cent | [Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 3.3, p. 10 |
| Magnetic cycles | Significance of agreement with Kepler, ZTF, ASAS-SN | none significant (p = 0.574, 0.790, 0.191) | [Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 3.4, p. 11 |
| Transit candidates | Gaia and TESS period agreement for 344 reported sources | 119 (34.6 per cent) | [Binnenfeld et al. 2026](../references/papers/binnenfeld2026_transiting_planets.md), Sect. 4.1, p. 7 |

The Cepheid table needs care: the 19,339 rows include 30 objects later found not to be Cepheids, and the revised `OK`/`UNCERTAIN` flag is described for a CDS table, so its presence in the archive is unconfirmed ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 4.3, p. 9).

For variable AGN the paper estimates a completeness of about 89 per cent and a purity of about 90 per cent; see [Variable AGN](../extragalactic/variable_agn.md).

## Spurious signals

### The scanning-law problem

Gaia samples a source at times set by the scanning law, and the image parameter determination (IPD) can make the measured flux depend on the scan angle. This creates scan-angle-dependent signals that mimic periodic variability ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 1, p. 2). Typical false periods sit near 30.9, 41.5 and 53.7 d ([Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 2.4, p. 4) and around 182 d ([Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 2.8, p. 7).

:::{warning}
40.9 million (16.2%) of the 252,327,141 `VARIABLE` sources with at least 10 field-of-view transits have dominant periods at scanning-law frequencies. A low false-alarm probability gives no protection. Use the `spurious_signal` table ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
:::

The GVD paper does not remove these sources. With $|$`spearman_g_ipd`$| \geq 0.8$ there are about 37 million (13 per cent) flagged `VARIABLE` and about 2 million flagged `POSSIBLE`; only about 3 million of the `VARIABLE` ones have a `phot_variable_best_class`, and the remaining about 34 million "could be spurious variable sources and should be treated with caution" ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.4, p. 11).

### Cuts used by the papers

| Product | Cut on `spurious_signal` | Source |
| --- | --- | --- |
| General advice | abs(`phot_g_corr_ipd`) and abs(`phot_g_corr_exf`) below 0.5 to 0.8, depending on class and purity | [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 2, p. 3 |
| Rotation (Bronze tier) | abs(`phot_g_corr_ipd`) < 0.42 | [Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 2.4, p. 4–5 |
| Rotation period–amplitude sample | both $\leq 0.7$ | [Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 4.1, p. 13 |
| YSO table | abs(`phot_g_corr_ipd`) < 0.41 with abs(`phot_g_corr_exf`) < 0.8 and `phot_g_n_obs_common_xp` $\geq 10$, or `phot_g_n_obs_common_xp` $< 2$ (the paper writes `phot_g_nobs_common_xp`; corrected to the data-model name) | [Audard et al. 2026](../references/papers/audard2026_young_stellar_objects.md), Sect. 3.3, p. 5 |
| Cepheid candidates | `ripd` $< -0.7$ | [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 3, p. 7 |

### Galaxies, crowding and other contaminants

- Extended objects, sources with close neighbours and crowded fields are the most affected, including galaxies, long-period variables, eclipsing binaries, supernovae, young stellar objects and magnetically active stars ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 2, p. 3).
- Galaxies appear variable through the spurious signal. Of 3756 galaxies flagged variable with a low folded Abbe value, 3069 (about 82 per cent) have $|$`spearman_g_ipd`$| \geq 0.8$ ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.2, p. 9).
- Among `VARIABLE` sources with $|$`phot_g_corr_ipd`$| > 0.8$ and a best class, `GALAXY` has 742,197 sources (24 per cent), after `SOLARLIKE` (1,187,787) and `S` (940,503) ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Table 5, Sect. 4.4, p. 11). The paper notes that this signal "eases their identification" as galaxies (Sect. 4.2, p. 8).
- Crowded fields (Galactic Centre, Magellanic Clouds) show very high apparent detection rates, driven by Secondary sources with degraded photometry. In the densest pixel about 82 per cent of Primary and 54 per cent of Secondary sources are classified variable ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.3, p. 9).
- Eclipsing binaries are the main contaminant of rotation periods; Abbe $< 0.74$ and `minchi` $< 5.37$ (Gold and Silver tiers) separate rotators from binaries best ([Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), App. B, Table B.1, p. 25).

## What changed since DR3

- The non-variable reference is built from empirical p-values rather than the 75 per cent least variable stars per 0.1 mag, and Primary and Secondary sources have separate classifiers ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 1, p. 2).
- The GVD features are published for the first time in `vari_gvd_classifier_feature` ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 5, p. 12).
- Cepheids rise from about 15,000 to 19,339 rows, with a new NGC 6822 region, binarity, metallicities and quality indices ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 2, p. 2–7).
- The rotation catalogue gains magnetic cycles, flares and radial-velocity periods, and its detection efficiency rises by more than an order of magnitude ([Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Sect. 3.1, p. 8).
- YSOs get a dedicated characterisation table ([Audard et al. 2026](../references/papers/audard2026_young_stellar_objects.md), Sect. 1, p. 2). Symbiotic stars get a curated training set and synthetic H-alpha photometry ([Merc et al. 2026](../references/papers/merc2026_symbiotic_stars.md), Sect. 3, p. 3).

## Caveats

- `phot_variable_score` is uncalibrated and the 0.5 and 0.045 thresholds are fixed ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4, p. 7). No overall purity of the `VARIABLE` flag is given.
- Archive epoch photometry is not the cleaned series used by the variability pipeline, so reproducing pipeline results needs the same preprocessing ([Distefano et al. 2026](../references/papers/distefano2026_magnetic_activity.md), Data availability, p. 20–21). Epoch photometry errors also need renormalisation ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The YSO periodicity index $Q$ and class are unreliable for noise-dominated sources; use $R \geq 2$ with $R=$ `std_dev_over_rms_err_mag_g_fov`$^2$ ([Audard et al. 2026](../references/papers/audard2026_young_stellar_objects.md), Sect. 5.1.4, p. 11).
- Transit parameters are preliminary and carry no formal period or epoch uncertainties ([Binnenfeld et al. 2026](../references/papers/binnenfeld2026_transiting_planets.md), Sect. 2.4, p. 4).
- Cepheid orbital $\omega$ is meaningless for poorly determined small eccentricities ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 6.4, p. 19).
- Column names are not consistent across the papers: `spearman_ipd_g`, `spearman_g_ipd` and `phot_g_corr_ipd` denote the same quantity. Use the archive data model.

## Recommended practice

Select the high-probability GVD sources (query 1 of [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), App. A, p. 13):

```sql
SELECT source_id
FROM gaiadr4.vari_gvd_classifier_feature
WHERE gvd_probability>0.5
```

Retrieve the symbiotic-star sample (from [Merc et al. 2026](../references/papers/merc2026_symbiotic_stars.md), Sect. 3.1, p. 5):

```sql
SELECT DISTINCT(source_id)
FROM gaiadr4.vari_classifier_result
WHERE classifier_best_class_name = 'SYST'
```

:::{tip}
Our suggestion: for a clean variable sample, join `all_source_flags` to `spurious_signal` on `source_id`, keep `phot_variable_flag = 'VARIABLE'`, and require both $|$`phot_g_corr_ipd`$|$ and $|$`phot_g_corr_exf`$|$ below 0.5 to 0.8 as the GVD paper suggests. Then check the period distribution for peaks near 30.9, 41.5 and 53.7 d. This query is ours, not from a paper:

```sql
SELECT f.source_id, f.phot_variable_score
FROM gaiadr4.all_source_flags AS f
JOIN gaiadr4.spurious_signal AS s ON s.source_id = f.source_id
WHERE f.phot_variable_flag = 'VARIABLE'
  AND ABS(s.phot_g_corr_ipd) < 0.5
  AND ABS(s.phot_g_corr_exf) < 0.5
```

The cut removes true variables in crowded or extended cases; relax it for classes with intrinsically extended light, as the GVD paper advises depending on class and purity.
:::

For Cepheids, use `lc_quality_flag_g` $> 3$ and `uniformity_index_g` $> 0.95$ for well-sampled, high signal-to-noise light curves ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 2.7, p. 6).

## Open questions

- Whether the archive `vari_cepheid` carries the revised `OK`/`UNCERTAIN` flag, or only the initial classification with 30 non-Cepheids ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Data availability, p. 21).
- Why the rotation table has 18,237,848 rows while the paper quotes 18,295,881 sources.
- What purity to expect for the supervised classes other than those validated in the specialised papers; the classification paper is not part of our notes.
- No supernova- or transient-specific table is described in our notes.

## Sources

- [Gavras et al. 2026: general variability detection](../references/papers/gavras2026_variability_detection.md)
- [Ripepi et al. 2026: Cepheids](../references/papers/ripepi2026_cepheids.md)
- [Binnenfeld et al. 2026: transiting planet candidates](../references/papers/binnenfeld2026_transiting_planets.md)
- [Distefano et al. 2026: magnetic activity](../references/papers/distefano2026_magnetic_activity.md)
- [Audard et al. 2026: young stellar objects](../references/papers/audard2026_young_stellar_objects.md)
- [Merc et al. 2026: symbiotic stars](../references/papers/merc2026_symbiotic_stars.md)
- [Carnerero et al. 2026: variable AGN](../references/papers/carnerero2026_variable_agn.md)
- [Variable AGN](../extragalactic/variable_agn.md)
- [Gaia DR4 content and row counts](https://www.cosmos.esa.int/web/gaia/dr4)
- [Gaia DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)
