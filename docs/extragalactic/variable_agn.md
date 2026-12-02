# Variable AGN

This page answers which active galactic nuclei (AGN) Gaia DR4 identifies as variable, how the
catalogue was built, how pure and complete it is, and how it relates to `qso_candidates` and the
Gaia Celestial Reference Frame (Gaia-CRF4). It is for extragalactic researchers who want a
variability-selected quasar sample or need to remove background AGN from stellar lists.

## In short

- The table `vari_agn` has 1,966,371 rows (official count,
  [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4)); the sample is called GLEAN2
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 3.7, p. 6).
- 317,494 of them are not in Gaia-CRF4 (CANOE2), and 71,686 are in none of the main AGN
  catalogues examined; these are mostly very faint, $G\geq20$
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), abstract, p. 1).
- Completeness against Gaia-CRF4 is about 89% and purity about 90%, with a lower limit of 84%
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 4 and 5, p. 7–8).
- It is a variability-selected sample, not an AGN census
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 4, p. 7).
- Only about 2% (41,525) of the rows are also in `galaxy_candidates`
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 8, p. 15).
- Scanning-law frequencies can mimic variability. Use `spurious_signal`
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The crowding cut leaves the Galactic plane and the Magellanic Cloud centres empty
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 3.5, 6.3, p. 6, 9–10).

## What is in the release

| Table | Content | Source |
| --- | --- | --- |
| `vari_agn` | The 1,966,371 GLEAN2 sources: four mandatory parameters and 20 extra variability features | [Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 2, p. 2; Sect. 8, p. 14 |
| `qso_candidates` | Holds `vari_agn_membership_score`, published only there | Sect. 2.4, p. 4 |
| `vari_summary` | Light-curve statistics, for example `median_mag_g_fov`, `abbe_mag_g_fov` | Sect. 2.1 and 2.4, p. 3–4 |
| `spurious_signal` | `phot_g_corr_exf`, `phot_g_corr_ipd` | Sect. 3.6, p. 6 |

Columns users need in `vari_agn`:

| Column | Meaning | Source |
| --- | --- | --- |
| `fractional_variability_g` | Robust fractional flux variability in $G$ | Sect. 2.1, p. 2–3 |
| `structure_function_index`, `structure_function_index_scatter` | Slope of the structure function and its uncertainty; AGN typically above 0.25 | Sect. 2.2, p. 3 |
| `qso_variability`, `non_qso_variability` | Logarithms of the Butler & Bloom (2011) metrics | Sect. 2.3, p. 3–4 |
| 20 extra features | `beyond1std`, `ratio_mid20`, `ratio_mid35`, `ratio_mid50`, `ratio_mid65`, `ratio_mid80`, `linear_trend`, `max_slope`, `fraction_obs_near_median_mag`, `pair_slope_trend`, `max_deviation_over_median_mag`, `stetson_k`, `mean_variance`, `stetson_l`, `range_cumulative_sum`, `trimmed_range_over_median_flux`, `eta_e`, `anderson_darling`, `g_skew`, `half_range_g` | App. B, p. 16–20 |

The 20 features are new in DR4 and intended for machine-learning classification (Sect. 2.4,
p. 4). The three samples are GLEAN2 (all 1,966,371), CANOE2 (317,494 not in Gaia-CRF4; 245,808 of
them are in an external AGN catalogue) and the "New Candidates" (71,686) (Sect. 3.7 and 5, p. 6, 8).

## How the catalogue was built

GLEAN stands for "Gaia variabLE AgN" and CANOE for "CANdidates tO Explore". The chain is general
variability detection (probability at least 0.5), supervised classification, then the SOS-AGN
specific object study of the variability pipeline
([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 2, p. 2). The starting sample is 8,684,226
variable candidates; cuts were tuned on a preliminary Gaia-CRF4 of 1,888,148 AGN. The final
Gaia-CRF4 has 2,827,696 AGN (Sect. 3, p. 4, footnote 5).

| Step | Condition | Rows left |
| --- | --- | --- |
| At least 20 distinct-day epochs, score defined | | 5,815,129 |
| Classifier probability | `probability > 0.98` | 2,417,934 |
| Structure function | `structure_function_index > 0.25` | 2,170,103 |
| Butler & Bloom region | `qso_variability` between $-0.9$ and 0.8, `non_qso_variability` above $-0.05$, $-0.7\,$`qso_variability`$-0.33$ and $0.5\,$`qso_variability` | 2,141,344 |
| Abbe and RUWE | `abbe_mag_g_fov < 0.9`, `ruwe < 1.3`, `ruwe < -0.6 * abbe_mag_g_fov + 1.6` | 2,079,893 |
| Environment | `numdensity100asec < 0.007` arcsec$^{-2}$ | 1,973,028 |
| Scan angle | `phot_g_corr_ipd > -0.7` | 1,969,110 |
| Astrometry | $\lvert(\varpi+0.046)/\sigma_\varpi\rvert<5$ and `pm_chi < 5` | 1,966,437 |
| 66 contaminants removed by hand | | 1,966,371 |

Source: [Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 3.1–3.7, p. 5–7. The value 0.046 mas is the global
DR4 parallax zero point; `pm_chi` combines the proper-motion components and their correlation
(Eq. 9, p. 7). The colour-index cut of the first catalogue was dropped because it removed
interesting sources such as lensed quasar images (Sect. 3, p. 5).

Changes since the first catalogue (GLEAN, DR3, 872,228 objects): 20 distinct epochs instead of
20 field-of-view transits, one structure-function method instead of four, a new outlier operator,
20 extra features, and 66 instead of 34 months
([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 2, p. 2–3; Sect. 8, p. 14–15). GLEAN and GLEAN2 share 845,942 sources;
most GLEAN objects missing from GLEAN2 lack sufficient sampling (Sect. 3.7, p. 6).

## How good is it?

| Measure | Value | Source |
| --- | --- | --- |
| Completeness against Gaia-CRF4 | About 89% (1,648,877 of 1,852,425 variable CRF4 sources) | Sect. 4.2, p. 7–8 |
| Completeness against SDSS DR16Q | About 75%, 83% after normalising for Gaia non-detections | Sect. 4.1, p. 7 |
| Mean retained fraction over 22 catalogues | About 83% (about 65% for GLEAN); Quaia 0.95, DESI DR1 QSO 0.62 | Sect. 4.2, p. 7; Table 1, p. 8 |
| Purity | Lower limit 84%; about 96% if two independent selections count as proof; quoted about 90% | Sect. 5, p. 8; Sect. 8, p. 14 |

Completeness against Gaia-CRF4 as a function of magnitude (Sect. 4.3, p. 7; Fig. 11, p. 8):

| $G$ range | Completeness |
| --- | --- |
| above 21 | 0.15 |
| 20.5 to 21 | about 0.71 |
| 17.5 to 20.5 | above 0.90 (maximum about 0.95 at 18.5–19) |
| 14 to 14.5 | 0.35 |

The loss of bright sources is mainly due to the Butler & Bloom cut, which removes AGN with unusual
variability such as blazars. Parallaxes and proper motions follow the Gaia-CRF4 distributions,
also for the new candidates (Sect. 6.4, p. 10). Multi-wavelength checks: only 546 CANOE2 sources
(0.4%) have $W2-W3<1$ and 4,166 (3%) have $W1-W2<0.2$, a region shared with stars; more than 95%
of VLASS and 99% of RACS counterparts are compact ($C\leq2$); 57,202 CANOE2 sources have
eRASS:3 counterparts (Sect. 7.2–7.4, p. 11–14).

## Relation to other AGN products

- **`qso_candidates`.** It carries the variability score
  `vari_agn_membership_score`: the Mahalanobis distance to the Gaia-CRF3 AGN variability
  distribution, mapped to $\exp[-D^2/(2\rho^2)]$ with $\rho=2.7$ so that more than 90% of
  Gaia-CRF3 AGN score above 0.5. The score is the larger of the AGN and blazar values (Sect. 2.4,
  p. 4). The Apsis quasar redshifts (`redshift_qsoc`) live in the same table
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.3, p. 9).
- **Gaia-CRF4.** GLEAN2 is built around it: its cuts are tuned to keep Gaia-CRF4 sources, 84% of
  GLEAN2 are in it, and CANOE2 is defined as the rest. Gaia-CRF4 sources absent from GLEAN2 are
  mostly poorly sampled or not variable (Sect. 3.7 and 5, p. 6–8).
- **`galaxy_candidates`.** Only 41,525 GLEAN2 objects (about 2%) are also in the DR4 galaxy
  candidates; 20,320 are in CANOE2 and 4,880 are new candidates. They may be galaxies with an AGN
  nucleus (Sect. 8, p. 15).

For galaxy and quasar classification probabilities and redshifts see
[Galaxy and quasar candidates](galaxy_quasar_candidates.md). For general variability see
[Variability](../core/variability.md).

## Caveats

:::{warning}
The official known issues state that 40.9 million (16.2%) of the 252,327,141 `VARIABLE` sources
with at least 10 field-of-view transits have dominant periods at scanning-law frequencies. For
AGN and young stellar objects such peaks are a flag for inspection, not grounds for rejection;
use `spurious_signal` ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
:::

- Passive galaxies that look variable because of the scanning law cannot be excluded, although the
  `phot_g_corr_ipd` and RUWE cuts should remove most
  ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 8, p. 15). The variability paper recommends thresholds
  between 0.5 and 0.8 on $\lvert$`phot_g_corr_ipd`$\rvert$ and `phot_g_corr_exf` for spurious signals
  in general ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md)).
- Completeness drops below $G\approx17.5$ and above 20.5; sources with fewer than 20 distinct-day
  epochs are absent, and new candidates were observed less often (Sect. 4.3 and 6.3, p. 7, 10).
- Crowded regions are cut: the Magellanic Cloud centres are empty, with a dense annulus of new
  candidates around them that may include stellar contamination (Sect. 6.3, p. 9–10).
- The proper-motion cut removed 2,594 sources, some perhaps genuine AGN with intrinsic motion
  (Sect. 3.7, p. 7).
- Completeness refers to the preliminary Gaia-CRF4 (Sect. 3, p. 4, footnote 5).

## Recommended practice

The paper gives no ADQL. The conditions above are the selection itself; the following queries are
our suggestions.

:::{tip}
Our suggestion: to build a conservative variable-AGN sample, join `vari_agn` with
`spurious_signal` on `source_id` and apply the thresholds quoted from the variability paper;
to reject AGN from a stellar sample, test membership in `vari_agn`.

```sql
SELECT a.source_id, a.structure_function_index, a.fractional_variability_g
FROM gaiadr4.vari_agn AS a
JOIN gaiadr4.spurious_signal AS s USING (source_id)
WHERE ABS(s.phot_g_corr_ipd) < 0.5 AND s.phot_g_corr_exf < 0.5
```

The column names are as quoted in the papers; check them in the data model before use.
:::

:::{note}
Our inference: since the official data model prefers `astrometric_gof_al` to `ruwe`, a
re-derivation of the RUWE cut would need that column; the catalogue itself used `ruwe`.
:::

## Open questions

- The paper names five features for a "four-dimensional" membership space, so which four enter is
  unclear ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md), Sect. 2.4, p. 4).
- Gaia-CRF4 counts differ slightly (1,888,148 and 1,888,146), and the source table of
  `numdensity100asec` is not stated.
- Completeness against the final Gaia-CRF4 (2,827,696 AGN) is not given.

## Sources

- [Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md)
- [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md)
- [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md)
- [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) and
  [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)
