# Sartoretti et al. 2026: derivation and publication of the RVS data products

| Item | Value |
| --- | --- |
| Citation | Sartoretti, P., Blomme, R., Guerrier, A., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Derivation and publication of the RVS data products |
| DOI | [10.1051/0004-6361/202662452](https://doi.org/10.1051/0004-6361/202662452) |
| Local copy | `aa62452-26.pdf`, 45 pages |
| Bibliography key | `sartoretti2026_rvs_products` |
| Topics | Radial velocities, RVS spectra, G_RVS photometry, line broadening, invalidation flags |
| Used on | [Spectroscopy](../../core/spectroscopy.md) |

## What the paper delivers

This is the entry point to the Radial Velocity Spectrometer (RVS) content of Gaia DR4. The RVS
records slitless spectra at $R\simeq 11\,500$ over 846–870 nm of all sources brighter than the
on-board limit $G_{RVS}^{onboard}\simeq 16.2$ (abstract, p. 1). DR4 uses 66 months of data
(OBMT 1078.38, 25 July 2014, to OBMT 9100.30, 20 January 2020) (Sect. 2, p. 3). For the first time
the complete pipeline output is published, including measurements flagged invalid, and the epoch
(per-transit) radial velocities, G_RVS magnitudes, broadening velocities and spectra are published
too (abstract, p. 1; Sect. 1, p. 1–2). About 27 billion CCD spectra were processed (Sect. 4.2, p. 4).
The paper explains how each product is derived, how it is invalidated, how it is stored, and how to
choose between purity and completeness (Sect. 10, p. 32).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `gaia_source` | Only valid and consolidated source `radial_velocity`, `radial_velocity_error`, `vbroad`, `grvs_mag` and main quality parameters; check `radial_velocity_origin` and `vbroad_origin` for the provenance | Sect. 9, p. 31 |
| `all_source_rvs` | All source-level RVS results, valid and invalid, with validity flags, bit-coded `rv_invalid_reason`, `vbroad_invalid_reason`, `grvs_mag_invalid_reason`, template and atmospheric parameters, time-series statistics; 312 247 580 sources | Sect. 9, p. 31; Table 9, p. 33 |
| `all_source_flags` | `has_epoch_rv`, `has_epoch_rvs`, `has_all_source_rvs_rv`, `has_all_source_rvs_vbroad`, `has_rvs`, for filtering DataLink queries | Sect. 9, p. 31 |
| `rvs_epoch_parameters_single` (DataLink) | Epoch `radial_velocity`, `vbroad`, `grvs_mag` and flags of single-lined transits | Sect. 9, p. 31–33 |
| `rvs_epoch_parameters_double` (DataLink) | Epoch parameters of both components of double-lined transits | Sect. 6.1.1, p. 14–15 |
| `rvs_epoch_spectrum` (DataLink) | Epoch spectra in the barycentric frame, 961 bins of 0.025 nm from 846 to 870 nm | Sect. 5.2, p. 11 |
| `rvs_mean_spectrum` (DataLink) | Combined spectra, rest frame except for emission-line stars | Sect. 5.3, p. 12 |
| `rvs_two_body_orbit` | Line integral analysis (LIA) systemic velocity and semi-amplitude of assumed astrometric binaries | Sect. 6.2.2, p. 18 |
| `rvs_transit_description` | Per-CCD-spectrum status `ccd_status` and removal reason `ccd_invalid_reason` | Sect. 4.5, p. 5; Appendix C, p. 38–40 |
| `gaia_gap` | Time intervals excluded from processing (7.6% of the nominal time) | Sect. 2, p. 3 |

Counts (verbatim):

- Source RVs: 250 019 611 produced, 84 672 577 valid (Sect. 4.5, p. 6). In the BRIGHT sample
  ($G_{RVS}^{ext}\le 14$) 40 001 921 were computed and 5.1% are invalid; in the FAINT sample
  210 017 690 were computed and 77.8% are invalid (Table 4 notes, p. 20).
- Sources without any multi-transit RV: 658 745 (BRIGHT) and 61 569 224 (FAINT) (Sect. 6.2, p. 17).
- `grvs_mag`: 230 201 075 produced, 130 282 133 valid (Sect. 4.5, p. 6).
- `vbroad`: 7 139 909 produced, 2 594 988 valid (Sect. 4.5, p. 6; Sect. 8.2.1, p. 30).
- Combined spectra: 250 022 156, about 40% with S/N < 1. Epoch spectra: about 7 billion, about 83%
  with S/N < 1 (Sect. 5.3, p. 12; Sect. 5.2, p. 11).
- Epoch spectra exist for 296 037 326 sources, so about 16 million entries of `all_source_rvs` have
  none (Sect. 9, p. 31).
- Individual CCD spectra are not published; about 8 billion were removed during processing, 5.7
  billion of them because they could not be deblended (Sect. 5.1, p. 8; Sect. 11, p. 33).

Magnitude thresholds, all in $G_{RVS}^{ext}$ = `external_apparent_grvs` (Table 1, p. 6; Sect. 3, p. 3):

| $G_{RVS}^{ext}$ | Effect |
| --- | --- |
| $\le 11$ | Epoch RV is the median of three modules; source RV is the median of epoch RVs (Method 1) |
| $>11$ | RvFou only; source RV from the combined epoch CCFs (Method 2); vbroad invalid |
| $>12$ | No vbroad computed, no double-line detection, hot-star RV validity limit drops to 8500 K |
| $>14$ | FAINT mode: no epoch RVs, only source RV, source $G_{RVS}$ and spectra |
| $>14.4$ | Epoch `grvs_mag` invalid |
| $>16$ | Source RV and source `grvs_mag` invalid |
| $\approx 18$ | Faint limit of sources entering the pipeline |

New in DR4 compared with DR3: DR3 had 34 million RVs to $G_{RVS}=14$ from 34 months (Sect. 1, p. 1).
DR4 adds the FAINT mode, epoch products, all spectra, a machine-learning outlier probability
(`rv_single_outlier_probability`), UMAP-based cleaning, the NSS mode with LIA, an improved wavelength
calibration and a second-order straylight correction (Appendix A.7, p. 37). The vbroad validity
limit tightened from 12 to 11 (Sect. 8.1.1, p. 30). The DR4 minus DR3 $G_{RVS}$ difference is
+0.001 mag for $G_{RVS}^{ext}<12$ (Sect. 7.2.2, p. 27).

## Method

- **Pipeline.** Six pipelines run at CNES: SourceInit, EpochInit, Scatter, Calibration,
  FullExtraction and STAMTA, followed by a post-processing stage that sets all validity flags
  (Sect. 4.2, p. 4; Appendix A, p. 36–37). STAMTA has BRIGHT, NSS (about 1.5 million candidate
  astrometric binaries) and FAINT modes.
- **G_RVS zero point.** $ZP_{G_{RVS}}=21.318467$ mag (Sect. 4.4, p. 4). The CCD flux is
  $f^{CCD}_{G_{RVS}}=f^{CCD}_{meas}\times 10^{0.4\,(ZP_{G_{RVS}}-ZP_{t_{obs}})}$ (Eq. 1, Sect. 5.1, p. 10).
- **Epoch RV.** Template cross-correlation with RvDir, RvFou and RvMDM; double-lined transits for
  $G_{RVS}^{ext}\le 12$ with the TodCor method; a source with more than 10 double-lined transits
  gets `rv_assumed_sb2` (Sect. 6.1, p. 13–16).
- **Source RV.** Method 1: median, with $\sigma^{raw}=\sqrt{\pi/2}\,\sigma/\sqrt{\texttt{rv\_nb\_transits}}$.
  Method 2: combined CCF with $\sigma^{raw}_{V_R}=\sqrt{(C^2-1)/(M N C C'')}$ (Eq. 5–6, Sect. 6.2.1,
  p. 17). Method 5, the scan-angle model $V(\theta)=V_0+c\cos\theta+s\sin\theta$, is adopted for about 6000
  sources when $|V_0|<150$ km/s and either `scan_angle_signal_significance` > 25, or > 15 together
  with `ipd_frac_multi_peak` > 50 (Eq. 7, Sect. 6.2.1, p. 18).
- **Calibrated RV uncertainty.** $\sigma_{V_R}=f_{scale}\sqrt{(\sigma^{raw}_{V_R})^2+0.112^2}$ with
  $f_{scale}=1$ for $G^{ext}_{RVS}\le 11$, 1.3 for $11<G^{ext}_{RVS}\le 14$, and for $G^{ext}_{RVS}>14$ with
  $x=G^{ext}_{RVS}$: $f_{scale}=3.9478\times10^{-3}x^3+0.14786\,x^2-6.5161\,x+52.7110$
  (Eq. 8–9, Sect. 6.2.1, p. 18).
- **Epoch G_RVS error.** $\sigma_f=\sqrt{A^2+B\,\sigma_{int}^2}$ with
  $A=0.4\ln(10)\,\sigma_{min}\exp[0.4\ln(10)(ZP_{G_{RVS}}-G^{ext}_{RVS})]$, $\sigma_{min}=0.01$ mag,
  and $B$ a fifth-degree polynomial in $G^{ext}_{RVS}$ (Eq. 15–17, Sect. 7.1.1, p. 22–23).
  The multi-transit flux is the median of valid epoch fluxes, with error floor 0.002 mag in quadrature
  (Eq. 20–22, Sect. 7.2, p. 25).
- **vbroad.** RvFou maximises the CCF over trial broadening velocities, 0 to 600 km/s, in three
  iterations. It is deliberately not called $v\sin i$ because it includes macroturbulence, pulsation and
  unresolved binarity (Sect. 8.1, p. 27–29).
- **Atmospheric parameters and templates.** Parameters come from a literature compilation, Gaia DR3
  products, an internal estimate for $G\le12$, or defaults ($T_{eff}=5500$ K, $\log g=4.5$, [Fe/H] = 0)
  for 14.5% of stars; the template library has 6639 synthetic spectra (Appendix B, p. 37–38).

## Results and validation

- The RV uncertainty versus magnitude and template temperature is shown only graphically (Fig. 6,
  p. 18). It has a discontinuity at $G^{ext}_{RVS}=11$ and rises from about 8 mag, most for hot
  stars (Sect. 6.2.1, p. 18). Our by-eye reading of Fig. 6, not stated in the paper: for
  $3500<T_{eff}\le6500$ K the median error is about 0.1–0.2 km/s at $G^{ext}_{RVS}<10$, about 1 km/s
  near 12 mag and roughly 10 km/s near 16 mag.
- The paper quotes a precision of about 10 km/s at $G^{ext}_{RVS}\sim15.35$ with about 35%
  completeness and an estimated contamination of at least 5% (Appendix E, p. 42).
- The outlier rate ($|V_R|>525$ km/s) is below about 1% for $G^{ext}_{RVS}\le14$ and reaches several
  tens of per cent near 16.5 mag (Appendix E, p. 41).
- Multi-transit `grvs_mag` uncertainty: about 0.004 mag for $G^{ext}_{RVS}\lesssim8$, rising to
  about 0.3 mag at 16 mag (Sect. 7.2.2, p. 26). A split-half test shows the published uncertainties
  are conservative by about 20% (Appendix F.1, p. 43–44). Epoch uncertainties are conservative by
  about 1.5, but underestimated by about 1.6 for single-CCD transits (Sect. 7.1.4, p. 24).
- UMAP removes 1 031 895 sources as template mismatches, and the bad-CCF filter removes 26 648
  (Appendix D, p. 41).
- The number of used transits drops near $G^{ext}_{RVS}\sim7$–9 mag at the 2D-to-1D window
  transition (Sect. 4.5, p. 7; Fig. 2, p. 8).

## Caveats and usage advice

The recommended sample is the valid, consolidated content of `gaia_source`. For higher completeness,
start from `all_source_rvs` and accept sources whose only set bits are criteria you choose to bypass
(Sect. 10, p. 32). A valid source RV has `rv_invalid_reason` = 0. The flags are statistical and not
guaranteed for peculiar sources (Sect. 1, p. 1).

Source RV invalid bits (Table 4, p. 20), with the percentages of invalid BRIGHT / FAINT sources:

| Bit | Reason | Criterion | BRIGHT % | FAINT % |
| --- | --- | --- | --- | --- |
| 0 | `hot_star` | $G^{ext}_{RVS}\le12$ and `rv_template_teff` > 14500 K; or $G^{ext}_{RVS}>12$ and > 8500 K | 33.216 | 2.040 |
| 2 | `suspected_sb2` | `fraction_double_lined` >= 0.1 | 0.150 | – |
| 3 | `emission_line` | `fraction_emission_lines` > 0.4 or predefined list | 0.342 | – |
| 5 | `faint_star` | $G^{ext}_{RVS}>16$ | – | 50.589 |
| 9 | `invalid_ccf` | UMAP, BRIGHT only | 1.312 | – |
| 20 | `template_mismatch` | UMAP, BRIGHT only, or `rv_atm_param_origin` = 888 | 57.763 | 0.082 |
| 22 | `contamination` | list of 54 929 contaminated stars | 0.513 | 0.027 |
| 23 | `outlier_probability` | `rv_single_outlier_probability` = 2, or > 1 − 0.5 × ($G^{ext}_{RVS}$ − 14) | 7.437 | 88.945 |
| 26 | `no_outlier_probability` | faint source with NaN outlier probability | 0.000 | 10.989 |

Other bits (8, 12, 25, 27, 28) are minor. Bit 24 means no value was produced. Our inference from bits
5, 23 and 26: for $G^{ext}_{RVS}>14$ a valid RV needs $3700\le$ `rv_template_teff` $\le6500$ K, an
outlier probability below the linear cut (zero at 16 mag) and $G^{ext}_{RVS}\le16$. The paper
confirms that outside the temperature range all velocities were invalidated (Table G.1, p. 44).

The retention rule for $14<G^{ext}_{RVS}\le16$ is `rv_single_outlier_probability` $\le 1-0.5\,(G^{ext}_{RVS}-14)$,
with no filtering at $G^{ext}_{RVS}\le14$ (Appendix E, p. 42).

Known issues (Appendix G, Table G.1, p. 44–45):

- `all_source_flags.has_epoch_rv` is true for 296 460 293 sources, almost all, and does not indicate
  valid epoch RVs, which exist for only about 40 million sources (Table 9 notes, p. 33). Official
  advice: filter with `all_source_rvs.external_apparent_grvs < 14`.
- For the source `grvs_mag_error` at $G^{ext}_{RVS}>14$, a coding error (Eq. 23) makes the
  uncertainties slightly underestimated (Sect. 7.2, p. 25).
- `grvs_mag_mad` is not normalised by 1.4826 and is meaningless when `grvs_mag_nb_transits` = 0
  (Sect. 7.1.3, p. 23).
- `rv_assumed_sb2` is sometimes spurious, notably for large-amplitude pulsators such as RR Lyrae
  stars (Sect. 6.1.1, p. 15).
- `grvs_mag` is fainter than $G^{ext}_{RVS}$ for $G^{ext}_{RVS}\lesssim6$, probably because of the
  saturation correction applied to the external photometry (Sect. 7.2.2, p. 27).
- Emission-line detection (only $G^{ext}_{RVS}\le13$) is known to be too faint for reliable detection
  (Table G.1, p. 44).
- Combined spectra: continuum undulations in faint spectra; a wrong RV misaligns the rest-frame
  spectrum (flag `invalid_radial_velocity`); no combined spectrum for assumed SB2 stars, for sources
  with one valid transit, and for 31 sources with `fraction_emission_lines` exactly 0.4 (Sect. 5.3–5.4,
  p. 12–13).
- When comparing `grvs_mag` with an independent measurement, add $\sigma_{sys}\simeq0.6\,\sigma_{DR4}$ in
  quadrature (Appendix F.2, p. 45).

Illustrative selection (our construction from the column names above, untested; bit 23 is
8388608; the schema name follows the official `gaiadr4`):

```sql
SELECT source_id, radial_velocity_single, radial_velocity_single_error,
       rv_single_outlier_probability, external_apparent_grvs, rv_template_teff
FROM gaiadr4.all_source_rvs
WHERE (rv_invalid_reason = 0 OR rv_invalid_reason = 8388608)
  AND rv_single_outlier_probability <= 0.5
  AND external_apparent_grvs <= 16
```

## Extragalactic relevance

The paper does not discuss galaxies, quasars, M31 or M33, and the only Magellanic Cloud statements are
two. First, the median-RV sky map of even the invalid RVs shows the Magellanic Clouds, because
per-pixel medians of unreliable but unbiased values trace the mean velocity field (Sect. 6.2.3, p. 19;
Fig. 8). Second, the bad-CCF filter overlaps the LMC and SMC systemic velocities, affecting about 60
LMC stars and one SMC star (Appendix D.2, p. 41).

Our inference, not stated in the paper: valid RVs fainter than 14 mag are restricted to cool giants
(3700–6500 K), hot supergiants fainter than $G^{ext}_{RVS}=12$ are invalidated by the 8500 K cut, and
default templates for stars without parameters may bias Magellanic stars. Crowding matters: the RVS is
slitless, windows are about 1.3 arcmin long, brighter sources get priority above about 35 000
sources deg$^{-2}$, DR3 completeness fell to 25–30% in the densest bulge fields and 21% of all CCD
spectra could not be deblended (Sect. 2, p. 2).

## Where to look in the paper

- Table 1 (p. 6): all magnitude thresholds. Table 2 (p. 7): which transits enter which product.
- Fig. 2 (p. 8): transits per source. Fig. 3–4 (p. 13–14): S/N of combined spectra and example spectra,
  including M supergiants.
- Fig. 6 (p. 18): RV uncertainty versus magnitude and temperature. Fig. 7 (p. 21): valid fraction and
  dominant invalidation reasons. Fig. 8 (p. 22): sky maps of valid and invalid RVs.
- Tables 3–8 (p. 16, 20, 23, 27, 31): invalidation reasons for epoch and source RV, `grvs_mag`, vbroad.
- Table 9 (p. 33): archive tables. Appendix C (p. 38–40): `ccd_invalid_reason` and `ccd_status`.
- Appendix D–E (p. 39–42): UMAP and outlier-probability filters. Appendix G (p. 44–45): known issues.

## Errata and open questions

- The paper gives no RV zero-point correction and no numerical precision table; these are in Katz et
  al. 2026 (source radial velocities), which we did not read.
- The emission-line limit is $G^{ext}_{RVS}\le13$ in step 14 (Sect. 5.1, p. 10) but "$\le12$" in the
  Table 4 criteria (p. 20).
- P1 gives double-line detection for $G^{ext}_{RVS}\le12$; Blomme et al. 2026 App. B.4 says $G<11$.
- No archive volume or bulk-download route for DataLink products is given; see the archive papers
  (de Bruijne et al. 2026; De Teodoro et al. 2026).
- Whether quasars or galaxies have RVS products is not stated.
