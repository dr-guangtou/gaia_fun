# Hernández et al. 2026: the astrometric solution

| Item | Value |
| --- | --- |
| Citation | Hernández, J., Lindegren, L., Klioner, S., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. The astrometric solution |
| DOI | [10.1051/0004-6361/202662345](https://doi.org/10.1051/0004-6361/202662345) |
| Local copy | `aa62345-26.pdf`, 49 pages (manuscript dated 20 November 2026) |
| Bibliography key | `hernandez2026_astrometric_solution` |
| Topics | AGIS astrometry, goodness-of-fit statistics, reference frame, systematics, epoch astrometry |
| Used on | [Astrometry](../../core/astrometry.md), [Extended and compact sources](../../extragalactic/extended_sources.md), [Galaxy and quasar candidates](../../extragalactic/galaxy_quasar_candidates.md) |

## What the paper delivers

The paper describes the input data, models and processing of the core astrometric solution (AGIS) of Gaia DR4 and the validation done within the astrometry task (abstract, p. 1). DR4 uses observations from the first 66 months of nominal operations, 25 July 2014 to 20 January 2020, or 2005.5 d (Sect. 2.2, p. 3). The first 77.7 d were not used for astrometry, so the astrometric baseline starts on 11 October 2014 and is 1927.8 d or 5.28 yr, against 2.76 yr for DR3 (Sect. 2.2, p. 3).

DR4 gives full astrometry (position, parallax, proper motion, pseudocolour) for 1855 million sources and positions at J2017.5 for 865 million more. The high-confidence subset that is eligible for `gaia_source` has 1835 million and 147 million sources respectively (abstract, p. 1). The median formal parallax uncertainty is about 0.01 mas at G = 9 to 14 and about 0.4 mas at G = 20; for proper motion the values are about 0.005 and 0.2 mas yr$^{-1}$ (abstract, p. 1).

Four changes matter most to users. All solutions now have six parameters, because pseudocolour is always fitted and there are no five-parameter solutions (Sect. 7.1, p. 27). Three goodness-of-fit fields were rescaled (Sect. 7.1, p. 27; Appendix C, p. 43). The acceptance criteria were relaxed, so a new flag `unreliable_astrometry` was added (Sect. 4.4–4.5, p. 19). Epoch astrometry, epoch images and on-board detections are published for the first time (Sect. 5, p. 20). The global parallax zero point is about $-46$ µas, worse than in DR3 (Sect. 7.5, p. 31).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `all_source_astrometry` (ASA) | All AGIS DR4 solutions; `astro_pipeline = 3` selects the 2.72 billion converged secondary solutions (1855 million six-parameter, 865 million two-parameter) | Sect. 4.3, p. 18 |
| `gaia_source` | Consolidated table; only `quality_flag = 0` AGIS solutions enter, some about 9 million replaced by non-single-star, source-environment or crowded-field astrometry; about 95% of valid parallaxes and proper motions come from ASA | Sect. 1, p. 2; Sect. 7.6, p. 33 |
| `epoch_astrometry` (DataLink) | 129 625 750 708 records (one per field-of-view transit) for 2 793 008 451 sources, local plane coordinates with uncertainties and derivatives | Sect. 5.1, p. 20, 23 |
| `bright_source_epoch_astrometry`, `crowded_field_epoch_astrometry` | Epoch astrometry for 49 bright stars (see Delgado et al.) and 19 million crowded-field sources | Sect. 5.1, p. 21; Sect. 5.4, p. 25 |
| `epoch_image` (DataLink) | SM and AF CCD samples in electrons, bias-corrected only; 129 754 155 338 records | Sect. 5.2, p. 23–24 |
| `onboard_detection_af_xp` | All confirmed on-board detections, including spurious and never-downlinked ones; positions good to about 0.18 arcsec; about 20% of records match no catalogue object | Sect. 5.3, p. 24 |
| `frame_rotator_source` | Quasars actually used to fix the reference frame | Sect. 2.4.1, p. 6 |
| 10-parameter acceleration and jerk solutions | 14 253 041 "release candidates" passed to the non-single-star team; `astrometric_params = 2015` | Sect. 6.3, p. 26 |

Key columns, spelled as in the paper: `astrometric_params`, `visibility_periods_used`, `astrometric_sigma5d_max`, `astrometric_chi2_al`, `ruwe`, `astrometric_gof_al`, `astrometric_excess_noise`, `astrometric_n_obs_al`, `astrometric_n_good_obs_al`, `pseudocolour`, `pseudocolour_error`, `nu_eff_used_in_astrometry`, `ipd_gof_harmonic_amplitude`, `ipd_frac_multi_peak`, `ipd_frac_odd_win`, `ipd_frac_high_gof`, `unreliable_astrometry`, `quality_flag`, `astro_pipeline`, `blended`, `blended_transits`, `duplicated_source`, `astrometry_origin`, `tentative_parallax_bias` (Sect. 4–7, p. 17–34).

Counts and codes:

- The high-confidence sample (`astro_pipeline = 3` and `quality_flag = 0`) has 1 982 430 065 sources: 1 835 244 762 with six parameters and 147 185 303 with two. Of the six-parameter ones, 439 906 205 (23.97%) have `unreliable_astrometry = true` (Sect. 7.1, p. 27).
- `astrometric_params` is a bit code with the least significant bit for $\alpha$ and the seventh bit for pseudocolour. A six-parameter solution is $1011111_2 = 95$ and a position-only solution is 3 (Sect. 3.2, p. 8; Sect. 4.4, p. 19). The DR4 data model confirms that `astrometric_params` is 95 for six-parameter solutions. Acceleration and jerk solutions use 479 and 2015 (Sect. 3.2, p. 8).
- `quality_flag` bits: bit 0, $\sigma_{5d,max} > 100$ mas; bit 1, AGIS solution not converged; bit 2, fewer than 5 field-of-view transits used; bit 3, loser of a duplication; bit 4, classified spurious by IDU. A value of 0 is high confidence (Sect. 4.3, p. 18–19).
- `blended = 0` (non-blended observations, about 2.67 billion sources), `blended = 1` (blended only, about 33.6 million), `blended = 2` (mixed, about 14.1 million, "expected to have a poorer quality") (Sect. 4.3, p. 18).
- Magnitudes in all statistics are $G^*$, equal to `phot_g_mean_mag` for 99.4% of the sources and to `raw_g_mean_mag_all` otherwise; the paper's name, the data-model column is `raw_g_mean_mag` (Sect. 7.1, p. 27).

## Method

### Source model and colour

The standard model is uniform space motion with reference epoch J2017.5 (Sect. 3.1, p. 7). Five astrometric parameters are fitted, plus a pseudocolour $\hat\nu_{\rm eff} = \tilde\nu_{\rm eff} + \Delta\nu_{\rm eff}$, with a Gaussian prior $\Delta\nu_{\rm eff} \sim N(0, 0.085^2)$ in µm$^{-1}$. Hence `pseudocolour_error` cannot exceed 0.085 µm$^{-1}$ (Sect. 2.3, p. 5). The colour assumed in the solution, `nu_eff_used_in_astrometry`, comes from the DR3 photometric $\nu_{\rm eff}$ combined with a default of 1.43 µm$^{-1}$ and limited to 1.08–1.90 µm$^{-1}$. For 36.41% of the processed sources, mostly faint ones, the default was used (Sect. 2.3, p. 4–5). DR3 mixed five-parameter and six-parameter solutions, which gave different parallax biases (Sect. 2.3, p. 5).

### Calibration

The calibration model is much richer than in DR3: about 3.8 million along-scan and 1.8 million across-scan parameters, against 1.0 million and 0.05 million (Sect. 3.4, p. 11). New elements are small-scale (5-pixel) pixel calibration, magnitude, colour and saturation terms, a window de-centring dependence and a detailed across-scan-rate model (Sect. 3.4, p. 8–10; Sect. 3.5.4, p. 12). The IDU stage was rerun from scratch with a new detection and image-parameter determination (DIPD) that handles multi-peak images. Three IDU–AGIS iterations were tested, and two were found sufficient (Sect. 2.1, p. 2; Sect. 4.1, p. 15). The solution uses 27 303 540 primary sources (Sect. 4.2, p. 16). The coefficient $\delta C_{1,0}$ of the basic-angle model was not fitted, which the authors link to the $-46$ µas zero point (Sect. 3.5.3, p. 12).

### Goodness-of-fit statistics

These definitions are in Appendix C (p. 43–45). The along-scan chi-square is $\chi^2=\sum_l R_l^2 w_l/\tilde\sigma_l^2$ with $\tilde\sigma_l^2=\sigma_{{\rm IPD},l}^2+\epsilon_{{\rm cal},l}^2$, the degrees of freedom are $\nu = n_{\rm good}-6$, and the unit weight error is $u=\sqrt{\chi^2/\nu}$. The standard score is the Wilson–Hilferty transform

```{math}
z = G(u;\nu) = \sqrt{\tfrac{9\nu}{2}}\left[u^{2/3} - 1 + \tfrac{2}{9\nu}\right]
```

DR3 `ruwe` was $u_S = u/u_0(G,C)$, where $u_0$ is the 41st percentile of $u$ by $G$ and $G_{BP}-G_{RP}$. DR4 builds on this in three steps (Appendix C.1, p. 44–45):

1. The scaled UWE $u_S$ is computed with the pseudocolour as colour argument, and $u_0$ is the 39th percentile of $u$ for $G>13$ and the 32nd percentile for $G<13$.
2. The scaled score $z_S = G(u_S;\nu)$ is divided by an empirical function of magnitude, $z_R = z_S/z_0(G)$, with $z_0$ shown in Fig. C.2 (about 1.0 to 1.5, with a peak near 3.5 around $G=11$). This $z_R$ is the DR4 `astrometric_gof_al`.
3. The DR4 `ruwe` is $u_R = G^{-1}(z_R;\nu)$. It is therefore not the DR3 `ruwe`.

For 10 < G < 11 the unscaled $z$ had its mode near 3.5, so a cut $z>3$ would have rejected 76% of the sources. $z_R$ has $z_R>3$ for 20% of the sample, which implies about 72% of that sample agrees with the single-star model, rising to about 94% near $G=20$ (Appendix C.1, p. 44).

The source excess noise $\epsilon$ is the smallest value for which the minimised $Q=\sum_l R_l^2 w_l/(\tilde\sigma_l^2+\epsilon^2)$ does not exceed $\nu$ (Eq. C.13, p. 45). DR4 publishes the rescaled value as `astrometric_excess_noise` (Eq. C.15, checked on the PDF page, p. 45):

```{math}
\epsilon_R =
\begin{cases}
0 & u \le 1 \ \text{or}\ u \le u_0(G,C) \\
\epsilon\,\sqrt{\dfrac{u^2 - u_0(G,C)^2}{u^2 - 1}} & \text{otherwise}
\end{cases}
```

The unscaled $\epsilon$ is only available as `agis_source_excess_noise` in the epoch astrometry table, where the total variance per observation is `centroid_pos_error_al`$^2$ + `agis_source_excess_noise`$^2$ (Eq. C.17, p. 45). The field `astrometric_excess_noise_sig`, the DR3 significance $D=(\chi^2-\nu)/\sqrt{2\nu}$, is not provided in DR4. Its rescaled analogue $D_R=(u_R^2-1)\sqrt{\nu/2}$ is only "a crude approximation of the standard score", and the paper suggests $\max(0, z_R)$ instead (Appendix C.2, p. 45; Table C.1, p. 44).

The calibration excess noise $\epsilon_{\rm cal}$ replaces the DR3 attitude excess noise. It depends on time (60-d resolution), field of view, CCD and magnitude, and is generally 50 to 100 µas for G = 6 to 16 (Sect. 3.6.1, p. 14).

### Acceptance and the unreliable flag

A six-parameter solution is accepted if it converged and satisfies Eq. (42) (Sect. 4.4, p. 19):

```{math}
N_{\rm vpu} \ge 8 \quad \&\quad \sigma_{5d,\max} < 50\ \text{mas}
```

Here $N_{\rm vpu}$ is `visibility_periods_used` (observation groups separated by gaps of at least 4 d) and $\sigma_{5d,\max}$ is `astrometric_sigma5d_max`. Compared with DR3 the upper limit in $G$ was removed, the minimum $N_{\rm vpu}$ fell from 9 to 8, and the $\sigma_{5d,\max}$ threshold is 50 mas for all sources, whereas it was as small as 1.2 mas for G = 6 to 18 in DR3 (Sect. 4.4, p. 19). Otherwise only the two position parameters are kept with a Galactic prior (`astrometric_params = 3`). Two-parameter solutions enter `gaia_source` only if $N_{\rm tr,astr}\ge5$ and $\sigma_{\rm pos,max}<100$ mas (Eq. 43, p. 19). Sources closer than 0.12 arcsec (0.18 arcsec in DR3) are treated as duplicates, and the retained one gets `duplicated_source` (Sect. 4.4, p. 19).

An accepted six-parameter solution (`astro_pipeline = 3`, `quality_flag = 0`, `astrometric_params = 95`) is flagged `unreliable_astrometry = true` by Eq. (45) (Sect. 4.5, p. 20). With $R=\sigma_{5d,\max}/\gamma_4(G)$, $\gamma_4(G)=\min\left[10^{0.2\max(6-G,\,0,\,G-18)},\,10\right]$ and $\beta$ the ecliptic latitude (`ecl_lat`):

```{math}
R > 1.2 \;\;|\;\; N_{\rm vpu} < \max\!\left(10, \min(25,\, 5+40R)\right) \;\;|\;\; \left(\texttt{duplicated\_source} \;\&\; \texttt{blended}=0 \;\&\; |\varpi|>90 \;\&\; |\beta|<15^\circ\right)
```

In the PDF page image the equation is typeset exactly as above, with the three conditions combined by "|" (Eq. 45, p. 20). The text extraction shows an additional "$N_{\rm vpu}\ge 9$" above the first line, so it is unclear whether that condition is a prefix applying to all three terms (as in the first-clause reading "$N_{\rm vpu}\ge9$ and (...)"). Our inference: since the middle clause already tests $N_{\rm vpu}<10$ or more, the prefix would make sense as a joint requirement, but this should be checked against the DR4 documentation before the flag is re-implemented. Solutions with `quality_flag > 0` are also considered unreliable; accepted two-parameter solutions are not flagged; non-AGIS solutions have NULL (Sect. 4.5, p. 20). The official DR4 data model, verified by the coordinator, states that the flag is true for 441 million `gaia_source` sources and null for another 223 million.

### Reference frame

The six frame degrees of freedom were fixed with quasar lists and the AGIS Frame Rotator, and the solution is aligned to ICRF3 (Sect. 2.4.1, p. 5). ICRF3 sources matched to a preliminary solution gave 3352 matches. For the rotation, the 1 897 754 quasars of the DR3 "astrometric selection" (`astrometric_selection_flag = 'true'` in `gaiadr3.qso_candidates`) were cross-matched and filtered with the EDR3 astrometric cuts, leaving 1 887 935. After requiring suitability for the primary solution there were 1 883 052 candidates for the rotation and 3262 ICRF3 sources for the orientation (Sect. 2.4.1, p. 5–6). After outlier rejection, `frame_rotator_source` contains 2835 sources fixing the orientation and 1 874 286 fixing the rotation (p. 6). All these quasars belong to Gaia-CRF4, which has 2.83 million sources in total; the full CRF4 was not available when AGIS 4.8 was finished (p. 6). A new step in AGIS 4.8 applies the frame rotation determined from a six-parameter update of the primaries to the attitude used for all secondary solutions, so primaries and secondaries share one frame (p. 6). The paper gives no numerical spin values and defers CRF4 positions to Klioner et al. (2026) (Sect. 7.5, p. 30).

## Results and validation

### Formal precision versus magnitude

Table 10 (p. 28) gives statistics for the 1835 million high-confidence six-parameter sources. The first column uses all sources with $9\le G^*\le12$; the other columns use narrow bins around the quoted $G^*$ (Sect. 7.1, p. 27).

| Quantity | 9–12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| % with six parameters | 99.98 | 99.95 | 99.92 | 99.98 | 99.97 | 99.94 | 99.90 | 99.75 | 97.81 | 69.30 |
| $\sigma(\alpha)$ at J2017.5 (mas) | 0.0067 | 0.0070 | 0.0100 | 0.0150 | 0.0239 | 0.0398 | 0.071 | 0.141 | 0.315 | 1.549 |
| $\sigma(\delta)$ (mas) | 0.0056 | 0.0056 | 0.0081 | 0.0122 | 0.0195 | 0.0327 | 0.058 | 0.111 | 0.243 | 1.415 |
| $\sigma(\varpi)$ (mas) | 0.0084 | 0.0086 | 0.0123 | 0.0188 | 0.0301 | 0.0503 | 0.089 | 0.171 | 0.372 | 1.956 |
| $\sigma(\mu_{\alpha*})$ (mas yr$^{-1}$) | 0.0046 | 0.0048 | 0.0067 | 0.0101 | 0.0161 | 0.0268 | 0.048 | 0.096 | 0.216 | 1.024 |
| $\sigma(\mu_\delta)$ (mas yr$^{-1}$) | 0.0039 | 0.0040 | 0.0057 | 0.0085 | 0.0137 | 0.0228 | 0.040 | 0.080 | 0.176 | 0.968 |
| $\sigma(\hat\nu_{\rm eff})$ (µm$^{-1}$) | 0.0014 | 0.0016 | 0.0024 | 0.0037 | 0.0059 | 0.0099 | 0.017 | 0.032 | 0.057 | 0.083 |
| median $z_R$ (`astrometric_gof_al`) | 0.928 | 0.655 | 0.436 | 0.432 | 0.431 | 0.438 | 0.409 | 0.409 | 0.378 | 0.426 |
| median $u_R$ (`ruwe`) | 1.024 | 1.017 | 1.011 | 1.011 | 1.011 | 1.011 | 1.011 | 1.011 | 1.011 | 1.024 |
| % with $z_R>2$ | 36.3 | 33.0 | 28.3 | 25.2 | 22.3 | 21.1 | 19.0 | 17.5 | 15.1 | 16.4 |
| median $\epsilon_R$, $z_R>2$ only (mas) | 0.157 | 0.132 | 0.142 | 0.151 | 0.186 | 0.267 | 0.425 | 0.874 | 2.034 | 5.019 |
| mean `visibility_periods_used` | 39.6 | 39.0 | 38.6 | 38.4 | 37.9 | 37.4 | 36.9 | 35.3 | 31.6 | 12.7 |
| mean `ipd_frac_multi_peak` (%) | 2.7 | 2.9 | 2.7 | 2.8 | 2.3 | 2.1 | 2.5 | 3.4 | 3.4 | 1.8 |
| mean `ipd_frac_odd_win` (%) | 0.0 | 0.4 | 0.6 | 0.6 | 0.7 | 0.8 | 1.3 | 2.6 | 4.7 | 3.0 |
| mean `ipd_frac_high_gof` (%) | 5.3 | 3.2 | 2.8 | 8.0 | 4.9 | 6.9 | 0.9 | 0.6 | 0.2 | 0.2 |
| median `ipd_gof_harmonic_amplitude` | 0.161 | 0.121 | 0.077 | 0.080 | 0.082 | 0.080 | 0.078 | 0.078 | 0.078 | 0.124 |
| % `unreliable_astrometry` | 0.4 | 0.5 | 0.5 | 0.7 | 1.0 | 1.7 | 3.0 | 5.7 | 16.0 | 97.5 |

Table 11 (p. 28) gives the same for the 147 million two-parameter solutions. Their median position uncertainties are 16 to 29 mas at $G^*$ = 9 to 15 and fall to 4 to 6 mas at $G^*$ = 20 and 21. They have high mean `ipd_frac_multi_peak` (up to 55.5% at $G^*=15$) and large median `ipd_gof_harmonic_amplitude` (2.3 to 6.9 at $G^*$ = 9 to 14). Two-parameter solutions form 30.70% of the sources at $G^*=21$.

Other validation numbers:

- The formal uncertainties are underestimated by a moderate factor, usually 1.05 to 1.3, as seen from quasar parallaxes (Sect. 7.4, p. 30).
- The dispersion (robust scatter) of along-scan normal points is 4.4 µas in the preceding and 5.0 µas in the following field of view, against 14.9 and 16.6 µas for DR3 (Appendix A, p. 38).
- The minimum separation of two high-confidence sources is 0.12 arcsec, and there are many more neighbours at 0.15 to 0.6 arcsec than in DR3, which the authors credit to DIPD (Sect. 7.2, p. 28).
- The four brightest primary sources ($G$ = 2.31 to 2.90) have uncertainties and goodness of fit that are far too small because of an over-fitted calibration excess noise (Sect. 7.4, p. 30).

### Systematics

The median parallax of the Gaia-CRF4 quasars, equal to their median `tentative_parallax_bias`, is $-46$ µas, within a range from $-80$ to $-4$ µas. The DR3 value was $-20$ µas and the DR2 value $-28$ µas (Sect. 7.5, p. 31). The bias is more uniform than in DR3, with a much weaker colour dependence for $G^*<13$. The large-scale bias function is in Lindegren et al. (2026), and the paper suggests parallax $-$ `tentative_parallax_bias` as the simplest remedy, with caveats (Sect. 7.5, p. 31; Sect. 7.6, p. 34).

Table 12 (p. 30) gives the RMS of systematics, with DR3 values in brackets. The quasar sample is the Gaia-CRF4 sources brighter than $G^*=20$ (796 445 sources, p. 31). The angular scale is the standard deviation of the Gaussian smoothing kernel.

| Sample | Angular scale | Parallax (µas) | Proper motion, one component (µas yr$^{-1}$) |
| --- | --- | --- | --- |
| QSO | > 10° | 7.1 (7.7) | 3.2 (8.0) |
| QSO | > 7° | 7.5 (8.2) | 3.4 (9.1) |
| QSO | > 5° | 7.7 (8.7) | 3.5 (9.9) |
| QSO | > 3° | 8.0 (9.5) | 3.7 (11.0) |
| QSO | > 2° | 8.0 (10.1) | 3.8 (11.8) |
| QSO | > 1° | 8.0 (11.6) | 4.1 (13.4) |
| LMC, G = 16–18 | 0.1–4.5° | 2.9 (7.3) | not given |
| LMC, G = 18–20 | 0.1–4.5° | 3.5 (11.4) | not given |

On scales above 1° the parallax systematics fall by a factor 0.7 relative to DR3, and above 10° by only 0.9. On the small scales probed by the LMC the reduction is 0.3 to 0.4 (Sect. 7.5, p. 31). The LMC lies near the ecliptic pole, so its roughly 3 µas may be unrepresentative for most of the sky (p. 31). The quasar proper-motion systematics are reduced by 0.3 to 0.4 and are now dominated by the pattern of the acceleration of the Solar System barycentre. Subtracting the expected 5 µas yr$^{-1}$ Galactic acceleration lowers the RMS from 3.5 to 2.8 µas yr$^{-1}$ at 5° smoothing (p. 32). A new "proximity bias" affects pairs separated by less than about 4 arcsec: up to about 13 µas for separations below 1 arcsec, possibly absent for $G^*<13$ (p. 32).

## Caveats and usage advice

- The paper advises using `astrometric_gof_al` as "the" goodness-of-fit measure in place of `ruwe`. For values above about 3 or 5, `astrometric_excess_noise` estimates the angular size of the mismatch. A large `astrometric_gof_al` does not necessarily mean bad parameters, but usually means the uncertainties are underestimated by more than the typical factor (Sect. 7.6, p. 33). No numerical `ruwe` cut is recommended. Thresholds tuned on DR2 or DR3 `ruwe`, `astrometric_excess_noise` or its significance cannot be reused directly (Appendix C, p. 43–44).
- `unreliable_astrometry` is a warning, not a rejection criterion. About 24% of the high-confidence six-parameter sources carry it, mostly faint ones (median G = 20.7); only 0.6% (1.7%) for G < 16 (G < 18). About 8% of the 1.88 million frame-rotator quasars carry it, and for them it is safe to ignore (Sect. 4.5, p. 20–21).
- Further filters named by the paper are `blended = 0` (removes about 20 million sources), `duplicated_source = 'false'` (about 23 million), `sea_env_flag = 0` (about 576 million), the `ipd_*` statistics, `visibility_periods_used`, `scan_direction_strength_k*` and `parallax_pseudocolour_corr`. No universal recipe is given (Sect. 7.6, p. 34).
- The paper warns against running this query without further conditions (Sect. 7.6, p. 32–33):

```sql
SELECT source_id FROM gaiadr4.all_source_astrometry
WHERE astro_pipeline = 3
AND quality_flag = 0
AND astrometric_params = 95
```

- The ASA processing assumes point-like images and uniform motion (Sect. 7.6, p. 33).
- The pseudocolour is prior-dominated at the faint end ($\sigma(\hat\nu_{\rm eff})=0.083$ µm$^{-1}$ at $G^*=21$, Table 10, p. 28). Our inference: it is informative only for brighter sources.
- Do not use Sky Mapper (SM) epoch astrometry if avoidable: no calibration excess noise was estimated for it, so its along-scan uncertainties are strongly underestimated (Sect. 5.1.4, p. 23). The epoch $z$ coordinate (`calc_pos_ac`) is a model value and must not be treated as an observation (Sect. 5.1.3, p. 22).
- Re-fitting the core solution from epoch astrometry reproduces it to about 1 µas only if `agis_source_excess_noise` is used (Sect. 3.6.2, p. 15; Appendix D.1, p. 45). A Python implementation is at https://www.cosmos.esa.int/web/gaia/gaia-source-update (p. 45).
- The generous acceptance criteria let in many bad solutions, for example mirrored parallaxes of about $\pm150$ mas from mixed-up binary components near the ecliptic (Sect. 4.5, p. 20).
- The paper also notes that high `ipd_frac_multi_peak` and `ipd_frac_high_gof` for many sources with $z_R \lesssim -2$ is surprising and might indicate a problem in the computation of $z_R$ (Sect. 7.3, p. 30).
- The paper refers to the DR4 "Known issues" page, https://www.cosmos.esa.int/web/gaia/dr4-known-issues (footnote 20, p. 33).

## Extragalactic relevance

The paper does not discuss how galaxies or marginally resolved compact systems appear in the astrometric solution. What it says in passing:

- Quasars fix the reference frame (see Method). The 1.88 million quasars are the astrometrically well-behaved subset of the DR3 quasar candidates (Sect. 2.4.1, p. 5–6). Their parallax distribution is shown in Fig. 17 (p. 32).
- `ipd_frac_high_gof` "could indicate an extended object, unresolved but elongated double-star image, or similar" (Sect. 7.1, p. 27). A high `ipd_gof_harmonic_amplitude` indicates an elongated or asymmetric image (Sect. 7.3, p. 29).
- Where $\epsilon_R$ is large, it can be interpreted physically, for example "in terms of the angular extent of the object or of its orbit" (Appendix C.2, p. 45).
- The epoch images could be used for sources more complex than point sources, including galaxies and other extended objects, but only with substantial effort on the line and point spread function calibrations (Sect. 5.2, p. 23).
- The LMC and SMC serve as validation samples (Sect. 7.5, p. 31; Sect. 8, p. 35).

Our inference: for ultra-compact dwarf selection, the DR4 `astrometric_excess_noise` is a rescaled quantity with a different zero level than in DR3, no significance column exists, and six-parameter solutions with only 8 visibility periods are now returned for faint blended or extended objects, so cuts must be re-tuned on DR4 and combined with the `ipd_*` fields and `unreliable_astrometry`. The paper gives no figures for resolved galaxies.

## Where to look in the paper

- Table 3 and 4 (p. 9): calibration model components and gate/window-class partition.
- Fig. 2 and 3 (p. 14): calibration excess noise and $\epsilon_R$ versus magnitude.
- Table 7 (p. 16): primary-source selection cuts (`ruwe` < 1.5, `ipd_frac_multi_peak` < 3, `ipd_gof_harmonic_amplitude` < 2, `relegation_factor` < 25, `visibility_periods_used` ≥ 10).
- Table 9 (p. 18): `quality_flag` combinations and counts; Fig. 7 (p. 20): parallax histogram showing mirrored parallaxes.
- Table 10 and 11 (p. 28), Fig. 10 (p. 27): statistics and magnitude distributions; Fig. 11 (p. 29): angular resolution; Fig. 12 (p. 29): goodness of fit versus `ipd_gof_harmonic_amplitude`.
- Fig. 13 and 14 (p. 31): uncertainties versus magnitude; Fig. 17–19 (p. 32–34): quasar and LMC systematics maps; Table 12 (p. 30).
- Sect. 5 (p. 20–25): epoch astrometry, epoch images, DataLink access; Appendix C (p. 43–45): goodness-of-fit derivations and Table C.1 (p. 44); Appendix D (p. 45–50): local plane coordinates.

## Errata and open questions

- The grouping of Eq. (45) (`unreliable_astrometry`) is ambiguous between the PDF image and the text extraction (see Method). Check the DR4 documentation.
- The paper expects the DR4 to DR3 uncertainty ratios to beat 0.72 (parallax) and 0.38 (proper motion) and points to Sect. 7.4, but that section gives no ratios (Sect. 2.2, p. 3–4; Sect. 7.4, p. 30).
- The epoch field is named `calc_pos_ac` in Sect. 5.1.3 (p. 22) and `calculated_pos_ac` in Appendix D.4 (p. 50).
- The definitions of `ipd_frac_odd_win`, `ipd_frac_multi_peak` and `ipd_gof_harmonic_amplitude` are not given in this paper; they are in the DR4 documentation (Castañeda 2026).
- CRF4 spin and orientation numbers, and the large-scale parallax-bias function and angular covariances of the systematics, are in Klioner et al. (2026) and Lindegren et al. (2026), not in this paper (Sect. 7.5, p. 30–31; Sect. 7.6, p. 34).
