# Gavras et al. 2026: general variability detection

| Item | Value |
| --- | --- |
| Citation | Gavras, P., Rimoldini, L., Chornay, N., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. General variability detection |
| DOI | [10.1051/0004-6361/202663243](https://doi.org/10.1051/0004-6361/202663243) |
| Local copy | `aa63243-26.pdf`, 17 pages, accepted 2026-11-24 |
| Bibliography key | `gavras2026_variability_detection` |
| Topics | Variability detection, spurious variability, extended and crowded sources |
| Used on | [Variability](../../core/variability.md), [Extended and compact sources](../../extragalactic/extended_sources.md) |

## What the paper delivers

The general variability detection (GVD) module is the first stage of the Gaia variability pipeline. It decides, for every source with at least five clean G-band field-of-view (FoV) transits, how likely it is to be variable whatever the variability type, so that downstream modules only process qualified sources (abstract, p. 1; Sect. 1, p. 2). The inputs are the per-FoV and per-CCD G epoch photometry and the integrated $G_{BP}$ and $G_{RP}$ photometry, for Galactic and extragalactic sources alike (Sect. 1, p. 2). About two billion sources receive a variability probability, and the classifier features are published for about 403 million of them (abstract, p. 1). DR4 covers 66 months, 25 July 2014 to 20 January 2020 (Sect. 1, p. 2).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `all_source_flags` | `phot_variable_score` (uncalibrated posterior probability) for 1952 million sources and `phot_variable_flag` | Sect. 4, p. 6–7 |
| `vari_gvd_classifier_feature` | New in DR4: classifier features, `is_primary` and `gvd_probability` for the 403 million VARIABLE or POSSIBLE sources | Sect. 4, p. 7; Sect. 5, p. 12 |
| `vari_summary` | Per-source statistics such as `reduced_chi_squared_mag_g_fov`, `num_selected_g_fov`, `time_duration_g_fov`, `trimmed_range_mag_g_fov` | Sect. 3, p. 4; App. A, p. 13 |
| `spurious_signal` | `phot_g_corr_ipd` and `phot_g_corr_exf`, the indicators of scan-angle-dependent artefacts | Sect. 2, p. 3; Sect. 4.2, p. 9 |

Values of `phot_variable_flag` (counts in parentheses are for the subset in `gaia_source`; Sect. 4, p. 7):

- `VARIABLE`: 291 (281) million, namely `phot_variable_score` $\geq 0.5$ plus 12.96 (12.91) million sources flagged by the special variability detection (SVD) modules at lower scores.
- `POSSIBLE`: 112 (111) million, $0.045 \leq$ score $< 0.5$.
- `NON_VARIABLE`: 1549 (1542) million, score $< 0.045$.
- `NOT_AVAILABLE`: 841 (67) million, fewer than five clean G transits.

The conclusions quote 278 million sources with `gvd_probability` $\geq 0.5$ and 114 million with $0.045 \leq$ `gvd_probability` $< 0.5$ (Sect. 5, p. 12). Our inference: 291 million minus the 12.96 million SVD-only flags gives the 278 million.

The features in `vari_gvd_classifier_feature` are 15 empirical p-values (for example `reduced_chi_squared_mag_g_fov_pval`, `stetson_mag_g_fov_pval`, `iqr_mag_g_fov_pval`, `abbe_mag_g_fov_left_pval`, `skewness_mag_g_fov_right_pval`) plus `median_mag_g_fov`, `median_mag_rp`, `median_mag_bp_minus_rp`, `std_dev_mag_bp_over_rp`, `pearson_bp_rp`, `log_range_mag_g_fov`, `log_std_dev_mag_g_ccd`, `log_std_dev_mag_g_fov`, `log_qso_var`, `non_qso_prob`, `spearman_ipd_g` and `abbe_folded_mag_g_fov` (Sect. 3.1–3.2.1, p. 5–6). The Primary classifier uses 23 features and the Secondary 19 (Sect. 3.2.1, p. 6).

New in DR4: the p-value approach to defining non-variable sources (DR3 used the 75 per cent least variable sources per 0.1 mag), separate Primary and Secondary classifiers, and the published feature table (Sect. 1, p. 2; Sect. 5, p. 12).

## Method

- **Empirical p-values.** Theoretical distributions fail because of unmodelled photometric systematics and magnitude dependence. Each metric is fitted in 0.1 mag bins, separately left and right of its mode, with $a\exp\{-[|x-\mathrm{mode}(x)|/b]^{c}\}$ (a linear function for Abbe), after excluding the outermost 8–16 per cent of each tail; the CDF of the fit gives the p-value (Sect. 3, p. 3). Fits use "6k catalogues" of up to 6000 sources per 0.1 mag bin, separately for Primary and Secondary sources (Sect. 3, p. 3).
- **Two-tailed metrics.** Abbe, skewness and kurtosis get a left and a right feature, and only the relevant side is populated for a source (Sect. 3, p. 4).
- **Primary and Secondary sources.** Primary sources go through the nominal photometric pipeline; any source needing special treatment is Secondary. These are not the astrometric Primary and Secondary sources (Sect. 1, p. 2).
- **Training.** Variable sources come from the supervised-classification training set, with classes above 1000 members damped by a power law (exponent about 0.8 for Primary, 0.9 for Secondary), giving about 120 thousand variable sources per source type (including galaxies). Non-variable sources come from the 6k catalogues with a flattened p-value distribution and a matched G distribution. Totals are about 244 thousand (Primary) and 253 thousand (Secondary) training sources (Sect. 3.2, p. 5–6).
- **Classifiers.** XGBoost trained on the H2O platform. Training contamination is 0.60 per cent (Primary) and 3.05 per cent (Secondary); the F1-score is 0.994 and 0.968 (Sect. 3.3, p. 6).
- **Quasar features.** `log_qso_var` is the logarithm of the reduced $\chi^2$ of a quasar variance model (Butler & Bloom 2011) adapted to Gaia DR4 by Carnerero et al. 2026; `non_qso_prob` is the matching non-quasar metric (Sect. 3.2.1, p. 6).

## Results and validation

- Detection rate: about 15 per cent of the roughly two billion processed sources are VARIABLE at score $\geq 0.5$ (Sect. 4, p. 7). The rate falls towards faint magnitudes and is higher for Secondary sources (Sect. 4.3, p. 9).
- Crowding: the highest-rate order-6 HEALPix pixel lies near the Galactic Centre, with 1.26 million objects of which only about 62 thousand are Primary. About 82 per cent of its Primary and 54 per cent of its Secondary sources are classified variable (Sect. 4.3, p. 9). High-rate areas are crowded fields such as the Galactic Centre and the Magellanic Clouds, where Secondary sources dominate (Sect. 4.3, p. 9).
- Literature cross-match (about 14 million sources, Gavras et al. 2023, DR4 version): `VARIABLE` 12 298 683 (0.85), `NON_VARIABLE` 1 843 920 (0.13), `POSSIBLE` 400 447 (0.03), `NOT_AVAILABLE` 10 719 (Table 2, Sect. 4.4, p. 11). Of 875 thousand literature constant stars, about 777 thousand are `NON_VARIABLE`; about 100 thousand are `POSSIBLE` (29 per cent) or `VARIABLE` (71 per cent) (Sect. 4.4, p. 10–11).
- Median `trimmed_range_mag_g_fov` is 0.05 mag for `POSSIBLE` and 0.20 mag for `VARIABLE` sources (Sect. 4.4, p. 11).
- Table 1 (p. 10): fraction of sources with `abbe_mag_g_fov_left_pval` $< 0.01$ is 0.999 for BLAZAR (7 859 sources), 0.970 for SN (3 159) and for AGN (2 296 618), and 0.568 for SOLARLIKE (6 758 593), using `classifier_best_class_name`.

## Caveats and usage advice

Spurious variability is deliberately kept. Extended objects, sources with close neighbours and crowded fields are the most affected, including galaxies, long-period variables, eclipsing binaries, supernovae, young stellar objects and magnetically active stars (Sect. 2, p. 3).

```text
Using the field names in the gaiadr4.spurious_signal table, these spurious signals are typically filtered out using upper thresholds between 0.5 and 0.8 for | phot_g_corr_ipd | and phot_g_corr_exf, depending on the distribution of the particular class and the desired purity.
```

- With $|$`spearman_g_ipd`$| \geq 0.8$, about 37 million (13 per cent) `VARIABLE` and about 2 million (about 2 per cent) `POSSIBLE` sources show a possible spurious signal. About 3 million of the `VARIABLE` ones have a `phot_variable_best_class`; the remaining about 34 million "could be spurious variable sources and should be treated with caution" (Sect. 4.4, p. 11).
- `phot_variable_score` is uncalibrated, and the 0.045 and 0.5 thresholds are fixed (Sect. 4, p. 7).
- `abbe_folded_mag_g_fov` can be low for spurious periods, so spurious sources need the correlation cut above (Sect. 4.2, p. 8–9).
- Official Gaia DR4 known issue (Gaia website, not in the paper): 40.9 million (16.2%) of the 252,327,141 `VARIABLE` sources with at least 10 FoV transits have dominant periods at scanning-law frequencies. A low false-alarm probability gives no protection; use the `spurious_signal` table.

## Extragalactic relevance

- Extragalactic sources are processed like Galactic ones, and galaxies are part of the variable training sample (Sect. 1, p. 2; Sect. 3.2, p. 6).
- AGN vary on long timescales and show low Abbe values (Sect. 4.2, p. 7–8). Of AGN classified in `vari_classifier_result`, 97.0 per cent have `abbe_mag_g_fov_left_pval` $< 0.01$ (Table 1, p. 10). The dedicated variable-AGN catalogue is Carnerero et al. 2026, not this paper.
- Galaxies appear variable because of scan-angle-dependent signals tied to the image parameter determination. Their `abbe_folded_mag_g_fov` peaks near 0.4, "which, on the other hand, eases their identification" (Sect. 4.2, p. 8). Of 3756 galaxies flagged variable with `abbe_folded_mag_g_fov` $< 0.1$, 3069 (about 82 per cent) have $|$`spearman_g_ipd`$| \geq 0.8$ (Sect. 4.2, p. 9).
- Among `VARIABLE` sources with $|$`phot_g_corr_ipd`$| > 0.8$ and a best class, `GALAXY` is third with 742 197 (24 per cent), after SOLARLIKE (1 187 787) and S (940 503) (Table 5, Sect. 4.4, p. 11).
- Supernovae are a supervised class (3 159 sources) and appear among the sources prone to spurious signals (Table 1, p. 10; Sect. 2, p. 3).
- Our inference: for a "variable galaxy" or extended-source sample, require low $|$`phot_g_corr_ipd`$|$ and `phot_g_corr_exf` before trusting the flag.

## Where to look in the paper

- Fig. 6 and 10 (p. 5, 8): Abbe and folded Abbe distributions by type, including AGN and galaxies.
- Fig. 8 (p. 7): distribution of `phot_variable_score`.
- Fig. 11 (p. 8): $|$`spearman_g_ipd`$|$ of galaxies.
- Fig. 12–16 (p. 9–11): detection rate against magnitude, crowding and colour-magnitude position.
- Tables 1–5 (p. 10–11): class fractions, cross-match results and spurious-signal classes.
- Appendix A (p. 13–14): sample ADQL. Appendix B (p. 15–17): p-value distributions.

## Errata and open questions

- The paper writes the same feature as `spearman_ipd_g` (Sect. 3.2.1, p. 6), `spearman_g_ipd` (Sect. 4.2, p. 9) and `phot_g_corr_ipd` (`spurious_signal`); `outlier_median_g_fov_pval` in Sect. 3.1 appears as `outlier_median_mag_g_fov_pval` in Sect. 4. Check the archive schema.
- Query 2 uses `vari_best_class_name` in `galaxy_candidates` (App. A, p. 13), while other queries use `classifier_best_class_name`. Query 6 uses the pre-release schema `user_dr4rc3` (App. A, p. 14).
- The SIMBAD cross-match radius in Sect. 4.2 (p. 9) is garbled in the text as "500"; probably 5 arcsec, check the PDF.
- The DR4 time-series statistics differ between papers (here 0.5–2005.5 d and 60.52 transits on average; the magnetic-activity paper quotes 1866 d). Check which sample each describes.
