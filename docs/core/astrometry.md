# Astrometry

How was the DR4 astrometry made, what do its columns mean, how precise and accurate is it, and how do I select reliable astrometry? This page is for anyone who uses `parallax`, `pmra`, `pmdec`, positions or the quality columns of `gaia_source`, including extragalactic users who need to judge compact or faint sources.

## In short

- DR4 gives full astrometry (position, parallax, proper motion, pseudocolour) as six-parameter ("6p") solutions for 1855 million sources and positions only ("2p") for another 865 million. There are no five-parameter solutions any more. The subset that reaches `gaia_source` has 1835 million 6p and 147 million 2p solutions ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), abstract and Sect. 7.1, p. 1, 27).
- The astrometric solution covers 5.28 yr (1927.8 d) of the 66-month mission interval, against 2.76 yr for DR3, and refers to epoch J2017.5 ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.2, p. 3; Sect. 7.1, p. 27).
- The median formal parallax uncertainty is about 0.01 mas for G = 9 to 14 and about 0.4 mas at G = 20 ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), abstract, p. 1). Formal errors are underestimated by a factor of about 1.05 to 1.3 (Sect. 7.4, p. 30).
- Parallaxes are biased by several tens of µas. The quasar median is $-46$ µas, worse than in DR3. Subtract `tentative_parallax_bias` and read [Parallax zero point](parallax_zero_point.md).
- `ruwe`, `astrometric_gof_al` and `astrometric_excess_noise` were redefined and rescaled, and `astrometric_excess_noise_sig` was removed. Use `astrometric_gof_al` as the goodness-of-fit measure ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.6, p. 33).
- The relaxed acceptance criteria let many bad solutions through. The new flag `unreliable_astrometry` marks them, but it is a warning, not a cut ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.5, p. 19–21).
- The solutions in `gaia_source` do not all come from the core solution. `astrometry_origin` tells which processing chain supplied them ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.4, p. 19).
- Epoch astrometry (per-observation positions) is published for the first time, so you can refit any source with your own model ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 5, p. 20).

## What is in the release

### Tables

| Table | Content | Source |
| --- | --- | --- |
| `gaia_source` | Consolidated table with the best astrometry per source; only core solutions with `quality_flag = 0` enter. About 95% of valid parallaxes and proper motions come from the core solution | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.4, p. 19; Sect. 7.6, p. 33 |
| `all_source_astrometry` | Every core (AGIS) solution; `astro_pipeline = 3` selects the 2.72 billion converged solutions: 1855 million 6p plus 865 million 2p | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.3, p. 18 |
| `epoch_astrometry` (DataLink) | One record per field-of-view transit: 129 625 750 708 records for 2 793 008 451 sources | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 5.1, p. 20, 23 |
| `epoch_image` (DataLink) | CCD samples for all sources of the core solution, bias-corrected only | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 5.2, p. 23–24 |
| `onboard_detection_af_xp` | All confirmed on-board detections, including spurious ones; positions good to about 0.18 arcsec | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 5.3, p. 24 |
| `bright_source_astrometry` | 49 stars with G of 1.75 or brighter, from special observations; not in `gaia_source` | [Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 5–6, p. 6–8 |
| `frame_rotator_source` | Quasars that fixed the reference frame | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.4.1, p. 6 |

The row counts of the whole release are on the [DR4 page](https://www.cosmos.esa.int/web/gaia/dr4) and in [Release data products](../release/data_products.md).

### Solution types

| Type | `astrometric_params` | Parameters | Source |
| --- | --- | --- | --- |
| Six-parameter (6p) | 95 | position, parallax, proper motion, pseudocolour | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 3.2, p. 8 |
| Two-parameter (2p) | 3 | position at J2017.5 only; parallax and proper motion are not published | Sect. 4.4, p. 19 |
| Acceleration and jerk (10p) | 2015 | six parameters plus acceleration and jerk; 14 253 041 candidates passed to the non-single-star team | Sect. 3.2, p. 8; Sect. 6.3, p. 26 |

`astrometric_params` is a bit code with the lowest bit for $\alpha$ and the seventh bit for pseudocolour. The [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/) confirms 95 for 6p solutions. The pseudocolour is fitted for every source with a prior of $N(0,0.085^2)$ µm⁻², so `pseudocolour_error` never exceeds 0.085 µm⁻¹ ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.3, p. 5). The colour actually used in the solution is `nu_eff_used_in_astrometry`.

### Where the astrometry in `gaia_source` comes from

The core solution is superseded for some sources, which then carry another `astrometry_origin`. The competing chains are the non-single-star analysis (for example `'nss_two_body_orbit'`), the source-environment analysis and the crowded-field system. About nine million high-confidence core solutions are replaced this way, and the original core solution stays in `all_source_astrometry` ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 1, p. 2; Sect. 4.4, p. 19). The paper does not list the allowed values of `astrometry_origin` (see Open questions).

:::{warning}
`ruwe` is null for 2p solutions and for the SEA, CF and NSS origins, according to the [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/). About 3 million NSS sources have no parallax or proper motion in `gaia_source` and must be taken from the NSS tables ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)). See [Non-single stars](non_single_stars.md) and [Crowded fields](crowded_fields.md).
:::

## How it was made

- **Core solution.** AGIS fits the standard model of uniform space motion to along-scan CCD centroids, with a calibration model of about 3.8 million along-scan and 1.8 million across-scan parameters, against 1.0 million and 0.05 million for DR3 ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 3.4, p. 11). It was solved on 27 303 540 primary sources, and all other sources were then solved against that calibration ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.2–4.3, p. 16–18).
- **Image processing.** The intermediate data update was rerun from scratch with a new detection and image-parameter step (DIPD) that handles several sources and multi-peak images in one window (Sect. 2.1, p. 2).
- **Colour.** The assumed colour comes from DR3 photometry combined with a default of 1.43 µm⁻¹. For 36.41% of the processed sources, mostly faint, the default was used (Sect. 2.3, p. 4).
- **Blended observations.** `blended = 0` means non-blended observations only (about 2.67 billion sources), `blended = 1` blended only (about 33.6 million), and `blended = 2` a mixture (about 14.1 million, "expected to have a poorer quality") (Sect. 4.3, p. 18).
- **Bright stars.** Stars brighter than G = 1.75 were observed with forced "VO sync" windows. DR4 has solutions for 49 of them (20 with 6p, 29 with 2p). Hipparcos is still formally more precise for many ([Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 5–8, p. 6–11).

### Acceptance and fallback

A solution is accepted as 6p if it converged and $N_{\rm vpu} \ge 8$ and $\sigma_{5d,\max} < 50$ mas, where $N_{\rm vpu}$ is `visibility_periods_used` (groups of observations separated by at least 4 d) and $\sigma_{5d,\max}$ is `astrometric_sigma5d_max`. DR3 required 9 periods and a threshold as small as 1.2 mas for G = 6 to 18 ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.4, p. 19). Otherwise only the position is kept (`astrometric_params = 3`). Sources closer than 0.12 arcsec (0.18 arcsec in DR3) are treated as duplicates and one is kept, marked `duplicated_source` (same section).

### Quality flag

`quality_flag` is a bit code in `all_source_astrometry`: bit 0 for $\sigma_{5d,\max} > 100$ mas, bit 1 for a non-converged solution, bit 2 for fewer than 5 transits, bit 3 for the loser of a duplication, bit 4 for a source classified as spurious by the image processing. Only `quality_flag = 0` (1 982 430 065 sources) enters `gaia_source` ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.3, p. 18–19).

## Goodness-of-fit quantities

DR3 and DR4 use the same names with different meanings. The along-scan chi-square is $\chi^2=\sum_l R_l^2 w_l/\tilde\sigma_l^2$, with $\nu=n_{\rm good}-6$ degrees of freedom and $u=\sqrt{\chi^2/\nu}$ ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Appendix C.1, p. 43).

| Column | DR4 meaning | Change from DR3 | Source |
| --- | --- | --- | --- |
| `astrometric_chi2_al` | $\chi^2$ above | Same | Appendix C, p. 43 |
| `astrometric_gof_al` | Rescaled standard score $z_R=z_S/z_0(G)$, expected $N(0,1)$ for a good point-source fit | DR3 held the score $z_S$ without the final magnitude rescaling | Appendix C.1, p. 44 |
| `ruwe` | Rescaled unit weight error $u_R=G^{-1}(z_R;\nu)$ | Not the DR3 `ruwe`; the reference percentile and colour argument changed too | Appendix C.1, p. 44–45 |
| `astrometric_excess_noise` | Rescaled $\epsilon_R$ in mas, an additive angular misfit | Rescaled; DR3 gave the unscaled $\epsilon$ | Appendix C.2, p. 45 |
| `astrometric_excess_noise_sig` | Not provided | Removed; use `max(0, astrometric_gof_al)` | Appendix C.2, p. 45 |

The rescaled excess noise is

```{math}
\epsilon_R =
\begin{cases}
0 & u \le 1 \ \text{or}\ u \le u_0(G,C) \\
\epsilon\,\sqrt{\dfrac{u^2 - u_0(G,C)^2}{u^2 - 1}} & \text{otherwise}
\end{cases}
```

where $u_0$ is the 39th percentile of $u$ for $G>13$ and the 32nd percentile for $G<13$, taken in bins of magnitude and pseudocolour ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Appendix C, p. 44–45). The unscaled $\epsilon$ is only available as `agis_source_excess_noise` in the epoch astrometry.

The paper's advice is to use `astrometric_gof_al` as "the" goodness-of-fit measure in place of `ruwe`. For values above about 3 or 5, `astrometric_excess_noise` estimates the angular size of the mismatch. A large `astrometric_gof_al` does not necessarily mean wrong parameters, but the uncertainties are then underestimated by more than the typical factor (Sect. 7.6, p. 33). The data model agrees that `astrometric_gof_al` is more useful than `ruwe` and that values above about +3 indicate a bad fit ([DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)).

For typical sources the median $z_R$ is 0.4 to 0.9 and the median `ruwe` 1.01 to 1.02 (Table 10 below, Sect. 7.1, p. 28), so a `ruwe` cut copied from DR3 has a different meaning. The single-star model fits ($z_R\le2$) about 64% of bright (G < 12) and 85% of faint (G about 20) 6p sources (Sect. 7.6, p. 33).

:::{note}
Our inference: a goodness-of-fit threshold tuned on DR3 `ruwe` or `astrometric_excess_noise` cannot be carried over. Re-tune it on DR4 with `astrometric_gof_al` and `astrometric_excess_noise`, and check how the selection depends on G.
:::

### Image-parameter statistics

The paper only describes these columns briefly and defers definitions to the DR4 documentation. `ipd_gof_harmonic_amplitude` is sensitive to a change of along-scan image width or skewness with scan direction, so high values indicate an elongated or asymmetric image. `ipd_frac_high_gof` is new: the percentage of windows with a bad image goodness of fit but no second peak, which "could indicate an extended object, unresolved but elongated double-star image, or similar" ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.1, p. 27; Sect. 7.3, p. 29). For well-behaved sources at G* = 15, `ipd_gof_harmonic_amplitude` is roughly log-normal around 0.066 with a scatter of about 0.3 dex (Sect. 7.3, p. 29–30). `ipd_frac_multi_peak` and `ipd_frac_odd_win` appear in Tables 10 and 11 only. See [Extended and compact sources](../extragalactic/extended_sources.md) for their use with galaxies and compact stellar systems.

## How precise it is

Table 10 gives the statistics for the 1835 million high-confidence 6p sources, binned in $G^*$ (`phot_g_mean_mag` for 99.4% of the sources, `raw_g_mean_mag_all` otherwise; the paper's name, the data-model column is `raw_g_mean_mag`) ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.1, p. 27–28).

| G* | 9–12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Share with 6p (%) | 99.98 | 99.95 | 99.92 | 99.98 | 99.97 | 99.94 | 99.90 | 99.75 | 97.81 | 69.30 |
| $\sigma(\varpi)$ (mas) | 0.0084 | 0.0086 | 0.0123 | 0.0188 | 0.0301 | 0.0503 | 0.089 | 0.171 | 0.372 | 1.956 |
| $\sigma(\mu_{\alpha*})$ (mas yr⁻¹) | 0.0046 | 0.0048 | 0.0067 | 0.0101 | 0.0161 | 0.0268 | 0.048 | 0.096 | 0.216 | 1.024 |
| $\sigma(\mu_\delta)$ (mas yr⁻¹) | 0.0039 | 0.0040 | 0.0057 | 0.0085 | 0.0137 | 0.0228 | 0.040 | 0.080 | 0.176 | 0.968 |
| $\sigma(\alpha)$ (mas) | 0.0067 | 0.0070 | 0.0100 | 0.0150 | 0.0239 | 0.0398 | 0.071 | 0.141 | 0.315 | 1.549 |
| $\sigma(\delta)$ (mas) | 0.0056 | 0.0056 | 0.0081 | 0.0122 | 0.0195 | 0.0327 | 0.058 | 0.111 | 0.243 | 1.415 |
| Median `astrometric_gof_al` | 0.928 | 0.655 | 0.436 | 0.432 | 0.431 | 0.438 | 0.409 | 0.409 | 0.378 | 0.426 |
| Median `ruwe` | 1.024 | 1.017 | 1.011 | 1.011 | 1.011 | 1.011 | 1.011 | 1.011 | 1.011 | 1.024 |
| Share with `astrometric_gof_al` > 2 (%) | 36.3 | 33.0 | 28.3 | 25.2 | 22.3 | 21.1 | 19.0 | 17.5 | 15.1 | 16.4 |
| Median `astrometric_excess_noise`, sources with $z_R>2$ (mas) | 0.157 | 0.132 | 0.142 | 0.151 | 0.186 | 0.267 | 0.425 | 0.874 | 2.034 | 5.019 |
| Mean `visibility_periods_used` | 39.6 | 39.0 | 38.6 | 38.4 | 37.9 | 37.4 | 36.9 | 35.3 | 31.6 | 12.7 |
| Share `unreliable_astrometry` (%) | 0.4 | 0.5 | 0.5 | 0.7 | 1.0 | 1.7 | 3.0 | 5.7 | 16.0 | 97.5 |

The first column pools all sources with $9\le G^*\le12$. The 147 million 2p solutions have median position uncertainties of 16 to 29 mas at G* = 9 to 15 and 4 to 6 mas at G* = 20 and 21, and mostly sit at the faint end or have problematic images (Table 11, p. 28). The along-scan residual scatter for the brightest sources is 4.4 µas in one field of view and 5.0 µas in the other, against 14.9 and 16.6 µas in DR3 (Appendix A, p. 38). The formal improvement over DR3 expected from the longer baseline is a factor 0.72 in parallax and 0.38 in proper motion (Sect. 2.2, p. 3–4).

:::{note}
Our inference: at G* = 21 the 6p solutions are prior-dominated. Only 69.30% of sources have 6p, and 97.5% of those carry `unreliable_astrometry`, so very faint compact sources (for example distant ultra-compact dwarfs) have parallaxes with errors near 2 mas and proper-motion errors near 1 mas yr⁻¹, consistent with zero for any extragalactic target.
:::

### Systematics

- **Parallax zero point.** The median parallax of Gaia-CRF4 quasars, which equals their median `tentative_parallax_bias`, is $-46$ µas (range $-80$ to $-4$ µas). The DR3 value was $-20$ µas. The cause is that the basic-angle term $\delta C_{1,0}$ was constrained to zero ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 3.5.3, p. 12; Sect. 7.5, p. 31).
- **Angular scale.** Table 12 gives the RMS of the systematics of quasar (G* < 20) and LMC samples, with DR3 in brackets (Sect. 7.5, p. 30):

| Sample | Scale | Parallax (µas) | Proper motion, one component (µas yr⁻¹) |
| --- | --- | --- | --- |
| QSO | > 10° | 7.1 (7.7) | 3.2 (8.0) |
| QSO | > 5° | 7.7 (8.7) | 3.5 (9.9) |
| QSO | > 2° | 8.0 (10.1) | 3.8 (11.8) |
| QSO | > 1° | 8.0 (11.6) | 4.1 (13.4) |
| LMC, G = 16–18 | 0.1–4.5° | 2.9 (7.3) | not given |
| LMC, G = 18–20 | 0.1–4.5° | 3.5 (11.4) | not given |

- **Proper motions.** The quasar proper-motion systematics fell by a factor 0.3 to 0.4, and the DR4 map is dominated by the secular aberration pattern from the acceleration of the Solar System. After subtracting 5 µas yr⁻¹ of expected Galactic acceleration the RMS is 2.8 µas yr⁻¹ at 5° smoothing ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.5, p. 32).
- **Proximity bias.** Pairs closer than about 4 arcsec show a parallax bias up to about 13 µas, possibly absent for G* < 13 ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.5, p. 32). [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md) quote up to 15 µas for pairs closer than about 5 arcsec (App. B.6, p. 23).
- **Residual after the correction.** Quasars with G* ≤ 20 smoothed over 5° have a mean corrected parallax of $-0.3$ µas and a standard deviation of 3.5 µas, against $-46$ µas and 7.7 µas uncorrected ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 15–16). Small-scale (below about 10°) variations are not corrected and can exceed 10 µas for faint sources (abstract, p. 1). The angular covariance recipes are in Appendix E of that paper (p. 28–31).

The two papers quote different quasar numbers for the uncorrected bias ($-46$ µas for Gaia-CRF4 in Hernández et al. and a mean of $-55$ µas for G* ≤ 20 in Lindegren et al.) because the samples and statistics differ (Sect. 7.5, p. 31; Sect. 1, p. 1).

## Reference frame

The six frame degrees of freedom were fixed with quasars and the AGIS "Frame Rotator", and the solution is aligned to ICRF3 ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.4.1, p. 5).

| Quantity | Value | Source |
| --- | --- | --- |
| ICRF3 matches to a preliminary solution | 3352 | Sect. 2.4.1, p. 5 |
| Candidates for the rotation after astrometric filters | 1 887 935 (from 1 897 754 DR3 "astrometric selection" quasars) | p. 6 |
| Quasars eligible for the Frame Rotator | 1 883 052 for rotation, 3262 ICRF3 sources for orientation | p. 6 |
| Quasars actually used | 1 874 286 for rotation, 2835 for orientation (`frame_rotator_source`) | p. 6 |
| Gaia-CRF4 size | 2.83 million sources; all the quasars above belong to it | p. 6 |

The DR3 quasar sample came from the query `SELECT source_id FROM gaiadr3.qso_candidates WHERE astrometric_selection_flag = 'true'` (p. 5–6). In AGIS 4.8 the frame rotation is determined on a 6p update of the primaries and applied to the attitude, so primaries and secondaries share one frame (p. 6). The paper gives no numerical spin or orientation residuals and refers to Klioner et al. (2026) for the Gaia-CRF4 positions (Sect. 7.5, p. 30). Of the 1.88 million frame-rotator quasars, 8% have `unreliable_astrometry = true`, which the paper considers safe to ignore for them (Sect. 4.5, p. 20–21).

## What changed since DR3

| Item | DR3 | DR4 | Source |
| --- | --- | --- | --- |
| Astrometric baseline | 2.76 yr (1009 d) | 5.28 yr (1927.8 d) | Sect. 2.2, p. 3 |
| Reference epoch | J2016.0 | J2017.5 (1.5 yr later) | Sect. 7.1, p. 27 |
| Solution types | 5p and 6p | 6p and 2p only | Sect. 2.3, p. 5; Sect. 7.1, p. 27 |
| 6p acceptance | $N_{\rm vpu}\ge9$, $\sigma_{5d,\max}$ as small as 1.2 mas | $N_{\rm vpu}\ge8$, $\sigma_{5d,\max}<50$ mas | Sect. 4.4, p. 19 |
| Duplicate radius | 0.18 arcsec | 0.12 arcsec | Sect. 4.4, p. 19 |
| Excess noise | unscaled, with `astrometric_excess_noise_sig` | rescaled $\epsilon_R$, no significance column | Appendix C, p. 44–45 |
| `ruwe`, `astrometric_gof_al` | DR3 scaling | Rescaled, different meaning | Appendix C.1, p. 44 |
| Attitude excess noise | Used | Replaced by calibration excess noise | Sect. 3.3, p. 8 |
| New flags and columns | none | `unreliable_astrometry`, `ipd_frac_high_gof`, `blended`, `astrometry_origin`, `tentative_parallax_bias` | Sect. 4.3–4.5, 7.1, p. 18–27 |
| Parallax zero point (quasars) | $-20$ µas (CRF3) | $-46$ µas (CRF4) | Sect. 7.5, p. 31 |
| Epoch data | not published | epoch astrometry, epoch images, on-board detections | Sect. 5, p. 20 |

Most DR3 objects keep their `source_id`, but merges, splits and deletions changed others; match with `dr3_neighbourhood` (2,448,832,159 rows; [data access](../release/data_access.md)) ([DR4 page](https://www.cosmos.esa.int/web/gaia/dr4)). The data model confirms that there are no 5p solutions and that the new provenance columns exist ([DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)).

## Epoch astrometry

Epoch astrometry gives the along-scan coordinate $w$ of each field-of-view transit as local plane coordinates, corrected for aberration and light bending, with colour and parallax-factor information so that you can refit any model ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 5.1, p. 20–22; Appendix D.1, p. 45). Reproducing the core solution works to about 1 µas only if you use `agis_source_excess_noise`. Do not use Sky Mapper observations: no calibration excess noise exists for them, so their uncertainties are severely underestimated (Sect. 5.1.4, p. 23). [Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md) show the standard workflow: remove the bias at epoch level with $w_{\rm corr}(t_i)=w(t_i)-f_w(t_i)\,\Delta\varpi$ (Eq. 1, p. 2) and drop transits before 11 October 2014 02:54 UTC, blended transits and outliers (Sect. 2.1, p. 2). Their results for the 10 pc sample compare archive astrometry with their own fits (Sect. 3.7, p. 8). Note that the archive parallaxes are uncorrected, while their catalogue `parallax` includes the correction (Sect. 3.7, p. 8).

## Caveats

:::{warning}
- `unreliable_astrometry` is true for 441 million sources and null for another 223 million in `gaia_source` ([DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)). The flag is null for non-AGIS astrometry and for 2p solutions ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.5, p. 20). A comparison such as `unreliable_astrometry = false` therefore also drops the null rows; `IS NULL` has to be handled explicitly.
- Many good solutions are flagged. About 24% of high-confidence 6p solutions are flagged, mostly faint ones, and only 0.6% (1.7%) for G < 16 (G < 18) ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.5, p. 21).
:::

- The flag guards mainly against mixed-up cross-matches. A typical failure is the "mirrored parallax" of about $\pm150$ mas for ~0.3 arcsec pairs of similar brightness near the ecliptic ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.5, p. 20).
- Faint, structured or extended sources may have a sound-looking parallax that is affected by the source structure. The [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues) report significantly negative corrected parallaxes (typically 100 µas or more) for quasars and galaxies selected by structure-sensitive statistics; see [Extended and compact sources](../extragalactic/extended_sources.md).
- The four brightest primary sources ($G$ = 2.31 to 2.90) have much too small uncertainties and goodness of fit; refit them from epoch astrometry ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.4, p. 30).
- The known-issues page lists 118,920 source pairs in `gaia_source` closer than 120 mas ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- Bright-star astrometry is separate: the `source_id` values of the 49 VO sync stars are not in `gaia_source`, and the pipeline cannot separate two stars in one mosaic ($\alpha$ Cru A and B are confused) ([Delgado et al. 2026](../references/papers/delgado2026_brightest_stars.md), Sect. 5, p. 6; Sect. 7.1, p. 8–9).
- The paper itself notes that high `ipd_frac_multi_peak` and `ipd_frac_high_gof` for many sources with $z_R\lesssim-2$ is surprising and might point to a problem in $z_R$ ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.3, p. 30).

## Recommended practice

The paper gives no universal recipe and encourages users to choose cuts for their science ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.6, p. 34). It names these filters:

| Filter | Effect | Source |
| --- | --- | --- |
| `blended = 0` | removes about 20 million sources | Sect. 7.6, p. 34 |
| `duplicated_source = 'false'` | removes about 23 million sources | Sect. 7.6, p. 34 |
| `sea_env_flag = 0` | removes about 576 million sources | Sect. 7.6, p. 34 |
| cuts on `astrometric_gof_al`, `astrometric_excess_noise` | remove poor single-star fits | Sect. 7.6, p. 33 |
| `ipd_*` statistics, `visibility_periods_used`, `scan_direction_strength_k*`, `parallax_pseudocolour_corr` | remove binaries, crowded fields and poorly sampled sources | Sect. 7.6, p. 34 |

The paper gives this query for the 6p high-confidence sample and advises against running it without further conditions ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.6, p. 32–33):

```sql
SELECT source_id FROM gaiadr4.all_source_astrometry
WHERE astro_pipeline = 3
AND quality_flag = 0
AND astrometric_params = 95
```

:::{tip}
Our suggestion for a clean parallax sample from `gaia_source`, to be tuned for your science and not an official recommendation:

```sql
SELECT source_id, ra, dec, parallax, parallax_error,
       parallax - tentative_parallax_bias AS parallax_corrected,
       pmra, pmdec, astrometric_gof_al, astrometric_excess_noise
FROM gaiadr4.gaia_source
WHERE astrometric_params = 95
  AND astrometric_gof_al < 3
  AND (unreliable_astrometry = false OR unreliable_astrometry IS NULL)
  AND blended = 0
```

`gaia_source` has no `duplicated_source` column (it is in `all_source_astrometry`), and no
duplicate should reach `gaia_source`; 118,920 pairs closer than 120 mas still do, so remove them
as described in [known issues](../release/known_issues.md). Column names in this query were
checked against `records/dr4_datamodel_columns.csv`; the query was not run.

Add a cut on `visibility_periods_used`, a restriction of `astrometry_origin`, and an inflation of `parallax_error` by about 1.1 to 1.3. For statistical work with many sources, the systematic term does not average down; use the recipes in [Parallax zero point](parallax_zero_point.md). Where you have independent evidence that a source is well measured (for example the Frame Rotator quasars), you can ignore `unreliable_astrometry`.
:::

## Open questions

- The allowed values of `astrometry_origin` and the exact tables that hold the replaced solutions are not listed in the astrometry paper; check the data model.
- The grouping of Eq. 45 (`unreliable_astrometry`) is ambiguous between the PDF page and the text extraction (an extra condition $N_{\rm vpu}\ge9$ appears in the extraction only); see the [paper note](../references/papers/hernandez2026_astrometric_solution.md).
- Formal definitions of `ipd_frac_odd_win`, `ipd_frac_multi_peak` and `ipd_gof_harmonic_amplitude`, and recommended thresholds, are in the DR4 documentation, not in this paper.
- Numerical spin and orientation residuals of Gaia-CRF4, and the angular covariance of the proper-motion systematics, are not given in the astrometry paper.
- Section 7.4 of the paper promises DR4 to DR3 uncertainty ratios better than 0.72 and 0.38 but gives none ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.2, p. 3–4; Sect. 7.4, p. 30).
- No behaviour of galaxies or marginally resolved sources in the astrometric solution is quantified in the astrometry paper.

## Sources

- [Hernández et al. 2026: the astrometric solution](../references/papers/hernandez2026_astrometric_solution.md)
- [Delgado et al. 2026: astrometry of the brightest stars](../references/papers/delgado2026_brightest_stars.md)
- [Lindegren et al. 2026: parallax bias recipe](../references/papers/lindegren2026_parallax_bias.md)
- [Kervella et al. 2026: dynamics of the nearest stars](../references/papers/kervella2026_nearest_stars.md)
- [Gaia DR4 overview and row counts](https://www.cosmos.esa.int/web/gaia/dr4)
- [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)
- [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)
