# Carnerero et al. 2026: the second Gaia catalogue of variable AGN

| Item | Value |
| --- | --- |
| Citation | Carnerero, M. I., Raiteri, C. M., Distefano, E., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4: The second Gaia catalogue of variable active galactic nuclei |
| DOI | [10.1051/0004-6361/202663405](https://doi.org/10.1051/0004-6361/202663405) |
| Local copy | `aa63405-26.pdf`, 20 pages, manuscript dated 2026-11-26 |
| Bibliography key | `carnerero2026_variable_agn` |
| Topics | Variable AGN, quasars, Gaia-CRF4, light-curve variability |
| Used on | [Variable AGN](../../extragalactic/variable_agn.md), [Galaxy and quasar candidates](../../extragalactic/galaxy_quasar_candidates.md) |

## What the paper delivers

Starting from 8 684 226 variable candidates selected by the Gaia variability classification
module, the paper builds GLEAN2, a catalogue of 1 966 371 variable AGN candidates, using Gaia DR4
data only (abstract, p. 1; Sect. 3, p. 4). Of these, 317 494 are not in the Gaia-CRF4 reference
sample (the subsample CANOE2), and 71 686 are in none of the main AGN catalogues and are likely
new; both groups are mostly very faint, $G\geq20$ (abstract, p. 1). The completeness with respect
to Gaia-CRF4 is about 89% and the purity roughly 90% (abstract, p. 1). The catalogue is a sample
of AGN with detectable variability, not a complete AGN census (Sect. 4, p. 7).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `vari_agn` | The 1 966 371 GLEAN2 sources with four mandatory parameters and 20 additional variability features | Sect. 2, p. 2; Sect. 3.7, p. 6; Sect. 8, p. 14 |
| `qso_candidates` | `vari_agn_membership_score`, published only here | Sect. 2.4, p. 4 |
| `vari_summary` | Light-curve statistics used by the selection, for example `median_mag_g_fov`, `abbe_mag_g_fov` | Sect. 2.1, p. 3; Sect. 2.4, p. 4 |
| `spurious_signal` | `phot_g_corr_exf`, `phot_g_corr_ipd`, scanning-law correlations | Sect. 3.6, p. 6 |

Samples (Sect. 3.7, p. 6; Sect. 5, p. 8):

- GLEAN2 ("Gaia variabLE AgN 2"): 1 966 371 sources.
- CANOE2 ("CANdidates tO Explore 2"): 317 494 GLEAN2 sources not in Gaia-CRF4. Of these, 245 808
  are in at least one external AGN catalogue, and the remaining 71 686 form the "New Candidates"
  sample.

Mandatory parameters in `vari_agn`: `fractional_variability_g`, `structure_function_index` (with
`structure_function_index_scatter`), `qso_variability` and `non_qso_variability` (Sect. 2.1–2.3,
p. 2–4). A source lacking any of them is excluded (Sect. 2, p. 2). The 20 additional features,
new in DR4 and defined in Appendix B (p. 16–20), are `beyond1std`, `ratio_mid20`, `ratio_mid35`,
`ratio_mid50`, `ratio_mid65`, `ratio_mid80`, `linear_trend`, `max_slope`,
`fraction_obs_near_median_mag`, `pair_slope_trend`, `max_deviation_over_median_mag`, `stetson_k`,
`mean_variance`, `stetson_l`, `range_cumulative_sum`, `trimmed_range_over_median_flux`, `eta_e`,
`anderson_darling`, `g_skew` and `half_range_g`. They are meant for machine-learning
classification (Sect. 2.4, p. 4).

Compared with the first catalogue (GLEAN, DR3, 872 228 objects; Carnerero et al. 2023):
sources need at least 20 distinct Julian-day epochs instead of 20 field-of-view transits; the
structure-function slope uses one method instead of four; a new outlier operator is used; the
colour-index cut is dropped; and the 66-month baseline replaces 34 months (Sect. 2, p. 2–3;
Sect. 3, p. 5; Sect. 8, p. 14–15). GLEAN and GLEAN2 share 845 942 sources, and most GLEAN objects
missing from GLEAN2 lack sufficient sampling (Sect. 3.7, p. 6).

## Method

The chain is general variability detection (probability of at least 0.5 counts as variable),
then supervised classification, then the SOS-AGN module of the variability pipeline (Sect. 2,
p. 2). The reference is a preliminary Gaia-CRF4 with 1 888 148 AGN; the final Gaia-CRF4 has
2 827 696 AGN (Sect. 3, p. 4, footnote 5).

- Outliers: transits with uncertainty above 0.5 mag in $G$ or 1 mag in $G_\mathrm{BP}$, $G_\mathrm{RP}$ are removed
  (Sect. 2.1, p. 3).
- Robust fractional variability, with flux $F=10^{-0.4(G-ZP_G)}$ and $\mathrm{MAD}=1.4826\,\mathrm{median}|F_i-\tilde F|$:
  $\texttt{fractional\_variability\_g}=\sqrt{\mathrm{MAD}^2(F)-\langle\sigma_F^2\rangle}/\tilde F$
  (Eq. 1, Sect. 2.1, p. 2–3).
- Structure function $\mathrm{SF}(\tau)=\langle[\mathrm{mag}(t)-\mathrm{mag}(t+\tau)]^2\rangle$, in
  irregular logarithmic bins with about equal pair counts; the index is the slope fitted from
  $\log\tau=1$ to the lag of maximum SF, after removing points with $\sigma>0.2$ mag (Sect. 2.2,
  p. 3).
- Butler & Bloom metrics: $\mathrm{SF}_{BB}(\tau)=\eta^2+\sigma^2[1-\exp(-\tau/\tau_0)]$ with
  $\tau_0=1000$ d fixed, fitted on about 1.5 million Gaia-CRF3 AGN with at least 20 epochs
  (Sect. 2.3, p. 3–4).
- Membership score: a Mahalanobis distance $D^2$ in a four-dimensional variability space, mapped
  to $\exp[-D^2/(2\rho^2)]$ with $\rho=2.7$, so that more than 90% of Gaia-CRF3 AGN score above
  0.5. The final score is the larger of two values, one against Gaia-CRF3 AGN and one against
  BZCAT blazars with `range_mag_g_fov` > 1.8 (Sect. 2.4, p. 4). The text names five features
  (`qso_variability`, `non_qso_variability`, `structure_function_index`,
  `fractional_variability_g`, `abbe_mag_g_fov`) for a four-dimensional space, so which four enter
  is unclear.

Selection cuts, with counts remaining in SOS-AGN and in Gaia-CRF4 (Sect. 3, p. 4–7):

| Step | Condition | SOS-AGN | Gaia-CRF4 |
| --- | --- | --- | --- |
| Start: at least 20 epochs and score defined | from 8 684 226 | 5 815 129 | 1 777 517 |
| Classifier probability | `probability > 0.98` | 2 417 934 | 1 771 468 |
| Structure function | `structure_function_index > 0.25` | 2 170 103 | 1 700 978 |
| Butler & Bloom region | see block below | 2 141 344 | 1 694 993 |
| Abbe and RUWE | see block below | 2 079 893 | 1 689 800 |
| Environment | `numdensity100asec < 0.007` arcsec$^{-2}$ | 1 973 028 | 1 649 332 |
| Scan angle | `phot_g_corr_ipd > -0.7` | 1 969 110 | 1 648 882 |
| Astrometry | see block below | 1 966 437 | 1 648 882 |
| 66 contaminants removed by hand | | 1 966 371 | 1 648 877 |

```text
qso_variability > -0.9
qso_variability < 0.8
non_qso_variability > -0.05
non_qso_variability > -0.7 * qso_variability - 0.33
non_qso_variability > 0.5 * qso_variability
abbe_mag_g_fov < 0.9
ruwe < 1.3
ruwe < -0.6 * abbe_mag_g_fov + 1.6
|(parallax + 0.046) / parallax_error| < 5
pm_chi < 5
```

Here 0.046 mas is the global DR4 parallax zero point, and
$\texttt{pm\_chi}=\sqrt{(\alpha^2+\beta^2-2\alpha\beta\gamma)/(1-\gamma^2)}$ with
$\alpha=\texttt{pmra}/\texttt{pmra\_error}$, $\beta=\texttt{pmdec}/\texttt{pmdec\_error}$ and
$\gamma=\texttt{pmra\_pmdec\_corr}$ (Sect. 3.4–3.7, p. 5–7). The proper-motion cut removed 2 594
sources, some of which may be genuine AGN with intrinsic motion (Sect. 3.7, p. 7).

## Results and validation

- Completeness: about 89% against Gaia-CRF4, defined as sources retained over sources in the
  initial variable sample, 1 648 877 of 1 852 425 (Sect. 4.2, p. 7–8; Table 1, p. 8). About 98% of
  Gaia-CRF4 sources are classified variable (Sect. 4, p. 7).
- Against SDSS DR16Q in $+10<\delta<+50$ deg and $130<\alpha<220$ deg, the raw completeness is
  about 75% and 83% after normalising for sources Gaia did not detect (Sect. 4.1, p. 7).
- Over 22 external catalogues the mean retained fraction is about 83%, against about 65% for
  GLEAN. Examples: Quaia 0.95, Milliquas 0.81, SDSS DR16Q v4 0.81, DESI DR1 QSO 0.62, the lowest
  (Sect. 4.2, p. 7; Table 1, p. 8).
- Completeness against Gaia-CRF4 by magnitude: 0.15 for $G>21$, about 0.71 for $G=20.5$–21,
  above 0.90 for $G=17.5$–20.5 with a maximum of about 0.95 at 18.5–19, and 0.35 at
  $G=14$–14.5. The loss of bright sources is mainly due to the Butler & Bloom cut, for example
  blazars (Sect. 4.3, p. 7; Fig. 11, p. 8).
- Purity: a lower limit of about 84% (1 648 877 of 1 966 371 are in Gaia-CRF4), and about 96% if
  presence in at least two catalogues with different selections signals a genuine AGN; the paper
  quotes about 90% (Sect. 5, p. 8; Sect. 8, p. 14).
- Parallaxes and proper motions follow those of Gaia-CRF4, also for new candidates (Sect. 6.4,
  p. 10). The Galactic plane is essentially empty, and the Magellanic Clouds are empty in their
  centres with a dense annulus of new candidates around them (Sect. 6.3, p. 9–10).
- Infrared: 1 371 525 AllWISE matches; only 546 CANOE2 sources (about 0.4%) have $W2-W3<1$ and
  4 166 (about 3%) have $W1-W2<0.2$, a region shared with stars and with blazars (Sect. 7.2,
  p. 11).
- Radio: 20 955 FIRST, 48 610 VLASS, 18 221 NVSS and 24 469 RACS matches; more than 95% (VLASS)
  and 99% (RACS) have compactness $C\leq2$; about 98% of those with $R_L$ estimated are
  radio-loud ($R_L>10$) (Sect. 7.3, p. 12–13; Table 2).
- X-ray: 443 682 eRASS:3 identifications within 20 arcsec, of which 57 202 are CANOE2 and 5 405
  are new candidates, with new candidates faint in X-rays (Sect. 7.4, p. 14).

## Caveats and usage advice

- Completeness is low at the bright end and for $G>20.5$ (Sect. 4.3, p. 7). Sources with poor
  time sampling are absent, and new candidates were observed less often (Sect. 6.3, p. 10).
- The score `vari_agn_membership_score` is only in `qso_candidates`. The paper gives no cut for
  the catalogue, since all rows passed the selection (Sect. 2.4, p. 4).
- Contamination by passive galaxies that look variable because of the scanning law cannot be
  excluded, though the scan-angle and RUWE cuts should remove most (Sect. 8, p. 15). Our
  inference: since DR4 recommends `astrometric_gof_al` over `ruwe`, a re-derivation of the
  RUWE cut would need that column.
- The crowding cut removes sources in the Galactic plane and the Magellanic Clouds, so the
  catalogue does not cover crowded Local Group fields (Sect. 3.5, p. 6).
- Completeness refers to the preliminary Gaia-CRF4 (Sect. 3, p. 4, footnote 5).

## Extragalactic relevance

- Direct: about two million variable AGN with clean astrometry, a reference set of background
  quasars, and a list of 71 686 new faint candidates (abstract, p. 1).
- Host-galaxy contamination: the cross-match with the DR4 galaxy candidates gives only 41 525
  common objects (about 2%), of which 20 320 are CANOE2 and 4 880 are new candidates. They may be
  galaxies with an AGN nucleus (Sect. 8, p. 15). Objects with an important host contribution
  populate the "WISE blazar strip", and a tail of new candidates bright in the mid-infrared and
  faint in the optical may be inactive galaxies or mildly obscured AGN (Sect. 7.2, p. 11–12).
- Lensed quasar images are kept because the colour cut was dropped (Sect. 3, p. 5; Sect. 8,
  p. 15).
- Our inference: GLEAN2 can serve as a contaminant list for compact stellar systems, because
  AGN have stellar-like colours; globular clusters and UCDs are not discussed in the paper.

## Where to look in the paper

- Fig. 5 (p. 5): membership-score distributions for AGN, galaxies, RR Lyrae and Cepheids.
- Fig. 7–9 (p. 5–6): the selection regions; Fig. A.1 (p. 16): counts after each filter.
- Table 1 (p. 8): cross-match with 22 AGN catalogues; Fig. 11 (p. 8): completeness against $G$.
- Fig. 12–15 (p. 9–10): magnitudes, colours and sky distribution.
- Fig. 17–18 (p. 10–11): spectra of 4C 71.07 and 3C 273.
- Appendix B (p. 16–20): definitions of the 20 features.

## Errata and open questions

- Gaia-CRF4 has 1 888 148 sources in Sect. 3 (p. 4) and 1 888 146 in Sect. 4 and Table 1 (p. 7–8).
- The introduction speaks of five selection parameters (p. 2), the abstract of four mandatory
  ones (p. 1).
- The source table of `numdensity100asec` is not stated (Sect. 3.5, p. 6).
- Check against the final Gaia-CRF4 (2 827 696 AGN) whether the completeness changes.
