# Blomme et al. 2026: epoch RVS spectra and radial velocities

| Item | Value |
| --- | --- |
| Citation | Blomme, R., Frémat, Y., Marchal, O., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Epoch Radial Velocity Spectrometer spectra and radial velocities |
| DOI | [10.1051/0004-6361/202662554](https://doi.org/10.1051/0004-6361/202662554) |
| Local copy | `aa62554-26.pdf`, 21 pages |
| Bibliography key | `blomme2026_epoch_rvs` |
| Topics | Epoch spectra, epoch radial velocities, RV flags, RVS time series |
| Used on | [Spectroscopy](../../core/spectroscopy.md) |

## What the paper delivers

The paper describes the single transit analysis (STA) part of the RVS pipeline. It combines the
three CCD spectra of each transit into one epoch spectrum and derives the epoch radial velocity by
cross-correlation with a template (Sect. 2, p. 2). DR4 is the first release with epoch RVS spectra
and RVs. The archive holds 6 910 785 949 epoch spectra of 296 037 326 sources and 1 350 138 497
epoch RVs of 40 528 415 sources, limited to $G_{RVS}\le14$. Of these RVs, 696 260 959 (29 956 949
sources) are valid, just over half (Sect. 1, p. 1–2; Sect. 5, p. 9). Valid and invalid results are
both published.

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `rvs_epoch_spectrum` (DataLink) | `flux`, `flux_error`, `obs_time_rv`, `combined_ccds`, `deblended_ccds`, `index`, `combined_ccd_in_index`, `is_contaminated`, `normalisation_method`; barycentric frame, 0.025 nm step from 846 to 870 nm | Sect. 3.1, p. 3; Appendix A.4, p. 15 |
| `rvs_epoch_parameters_single` (DataLink) | `radial_velocity`, `radial_velocity_error`, `raw_radial_velocity_error`, `radial_velocity_mc_error`, `rv_invalid_reason`, `grvs_mag`, `vbroad`, `emission_lines`, `els_probability`, `expected_sig_to_noise`, `rv_systematic_corr`, `rv_outlier_probability`, `rv_outlier_condition`, `outlier_status`, `radial_velocity_status` | Sect. 3.2, p. 3; Table G.1, p. 20–21 |
| `rvs_epoch_parameters_double` (DataLink) | 787 312 double-lined epochs with `rv_validity_flag_primary`, `rv_validity_flag_secondary`, `rv_assumed_sb2` | Appendix B.4, p. 16 |
| `all_source_flags` | `has_epoch_rvs` (0 none; 1 for $G>14$; 2 for 12–14; 3 for $G\le12$) | Sect. 3.1, p. 3 |
| `rvs_transit_description` | Why a CCD spectrum or epoch spectrum is missing or of lower quality | Sect. 3.2, p. 4 |

Counts by processing run (Table 1, p. 2):

| Run | Transits | Sources |
| --- | --- | --- |
| Bright ($G_{RVS}^{ext}\le14$) | 1 943 626 498 | 39 192 635 |
| NSS (candidate astrometric binaries) | 78 649 015 | 1 468 031 |
| Faint ($>14$) | 6 997 778 533 | 271 586 914 |
| Total | 9 020 054 046 | 312 247 580 |
| Epoch RVs, single-lined / double-lined | 1 349 351 185 / 787 312 | 40 490 772 / 37 643 |
| Valid RVs, single / double | 695 483 605 / 777 354 | 29 919 407 / 37 542 |

Valid single RVs have `rv_invalid_reason` = 0; valid double RVs have both validity flags true
(Table 1 notes, p. 2). The epoch RVs of 9614 sources were already in the Focused Product Release
(Sect. 1, p. 1). The 243 419 sources with epoch RVs that are absent from `gaia_source` still appear
in `all_source_rvs`; 115 621 of them have a valid epoch RV (Sect. 3.1, p. 3; Sect. 6.2, p. 9).
Epoch RVs are not determined beyond $G_{RVS}=14$, and the faint run produces only epoch spectra and
CCFs (Sect. 2.2, p. 2; Appendix A.1, p. 14).

## Method

- **Spectra.** CCD spectra are background-subtracted, wavelength-calibrated, deblended where windows
  overlap, normalised, shifted to the barycentric frame, resampled to 0.025 nm, averaged, and
  renormalised by the median (Appendix A, p. 14–15).
- **Normalisation.** For $G\le12$ with median flux above 30 and a template temperature of 3500–6500 K
  a second-degree polynomial is used. A degraded normalisation (a constant, the median) is used for lower flux,
  for $T_{eff}\le3500$ K and when the polynomial fails. Hot stars are normalised against the
  template. Fainter spectra get a flux offset to the flux expected from `external_apparent_grvs`
  (Appendix A.3, p. 14–15).
- **Epoch RV.** Three methods, RvDir, RvFou and RvMdM, are compared with a template, and the median is
  kept. For $G<11$ about 48% of values come from RvDir, 26% from RvMdM and 23% from RvFou; fainter
  stars use RvFou only. The search range is −1000 to +1000 km/s (Appendix B.2, p. 15–16;
  Appendix B, p. 15).
- **Correction.** A magnitude-dependent RV offset from charge transfer inefficiency is fitted with a
  polynomial and removed by shifting the CCD wavelength grids; it is stored in `rv_systematic_corr`
  (Sect. 2.2, p. 2; Appendix B.3, p. 16). The RV uncertainty is corrected so that the z-score
  dispersion is 1; the paper prints $\mathrm{RV}_{uncert,corr}=\sqrt{A+B(G_{RVS})\times \mathrm{RV}_{uncert}}$,
  with $A$ a constant and $B$ a polynomial (Appendix B.3, p. 16). The correction is not applied to
  the double-lined table.
- **Monte Carlo error.** `radial_velocity_mc_error` is half the range between the 15th and 85th
  percentiles of offsets from 1000 simulated spectra per grid cell (Appendix F, p. 19).
- **Outlier statistic.** For uniformly distributed RVs in ±1000 km/s the standard deviation is
  $2000/\sqrt{12}=577$ km/s (Eq. 1, Sect. 5, p. 8).

## Results and validation

- **Accuracy and precision** (Sect. 6.3, p. 9–10; Fig. 15, p. 10). Against Soubiran et al. 2018 and
  APOGEE DR17, the accuracy (median Gaia minus ground-based RV) is "below 50 m/s" for most of the
  magnitude range. The precision from `radial_velocity_error` is better than 1 km/s up to
  $G_{RVS}=10$, then worsens quickly and reaches about 20 km/s at $G_{RVS}=14$. Deblended epochs
  have about 20–30% worse precision and no accuracy change.
- The z-score dispersion is somewhat below 1, so `radial_velocity_error` is slightly overestimated
  (Fig. 16, p. 11). `radial_velocity_error` jumps at $G_{RVS}=12$ because of the flux offset (Fig. 17, p. 11).
- **S/N.** The `expected_sig_to_noise` of epoch spectra peaks near 0.15; most have S/N < 1 (Sect. 4.1,
  p. 4). The measured median flux is used for $G\le12$ and the flux from `external_apparent_grvs`
  above 12.
- **Epochs per source.** A median of about 34 epochs per source with RV, up to 209, with a dip at
  $G_{RVS}\sim7$–9 from the 2D-to-1D window change (Sect. 4.2, p. 5; Sect. 6.2, p. 9).
- **Completeness of epoch spectra** relative to `gaia_source`: close to 1.0 for $G=5$–12 for
  `has_epoch_rvs` = 3, near complete to $G=16$ for all qualities, slowly declining, none beyond $G=18$
  (Sect. 4.2, p. 5; Fig. 4).
- **Outlier flagging** (Sect. 5, p. 7–8): the cut-off on `rv_outlier_probability` is 1.0 for bright
  stars and falls linearly to 0.0 at $G_{RVS}=14$. The contamination of the valid sample by unreliable
  RVs is below 1% to $G_{RVS}=13.2$ and about 7% at 14.0, and about six reliable RVs are flagged per
  unreliable one flagged.
- **Resolution.** Resampling degrades the resolution by about 4%, and boxcar smoothing of deblended
  spectra fainter than $G=14$ degrades it further (Sect. 4.3, p. 5–6).

## Caveats and usage advice

Epoch `rv_invalid_reason` bits (Sect. 5, p. 6–8; Table 2, p. 9):

| Bit | Reason | Note |
| --- | --- | --- |
| 1 | hot star | $G\le12$ and template $T_{eff}>14\,500$ K, or $G>12$ and $T_{eff}>8500$ K |
| 3 | emission line | RV is nulled for `emission_lines` = true; also all epochs of sources with `fraction_emission_lines` > 0.4 |
| 6 | large uncertainty | error of 1000 km/s or more |
| 8 | contamination | bright neighbour |
| 9 | outlier probability | dominant bit |
| 10 | scan-angle signal | `rv_single_method_used` = 5 |
| 11 | no RV from pipeline | always set for $G>14$; CCF maximum at the grid edge |
| 12 | excessive standard deviation | `rv_std_dev` >= 577 km/s |
| 13 | template mismatch | UMAP on the source, or `rv_atm_param_origin` = 888 |
| 14 | method discrepancy | two modules differ by more than 200 km/s ($G<11$) |
| 15 | duplicated transit | two transits closer than 1 s |
| 16 | only one valid transit | such sources often have spurious RVs |
| 17 | no atmospheric parameters | pipeline bug set $T_{eff}=0$ |
| 62 | other reasons | assumed SB2 |

- Flagging for assumed SB2 sources with mixed single- and double-lined transits was not always
  applied correctly. For the 36 679 stars with $0<$ `fraction_double_lined` $<1$, also consult the
  source `rv_invalid_reason` (Sect. 5, p. 6).
- Faint hot stars with a single epoch were not normalised because of an oversight, and their epoch
  spectra "are missing from the archive" (Sect. 4.4, p. 6).
- Epoch spectra contain NaN fluxes at the blue and red edges, and where masked samples align in all
  three CCDs; an individual CCD spectrum with more than 300 masked samples was removed
  (Sect. 4.3, p. 5).
- Normalised epoch spectra can have a continuum too low (Fig. 7); artefacts such as contamination
  wings and cosmic rays with charge transfer tails remain (Sect. 4.5, p. 6; Fig. C.3, p. 18).
- Noisy spectra can pick a secondary CCF peak because the red-most Ca II line coincides with another
  strong line at ±450 and ±930 km/s; this produces a stripe at +450 km/s for $G_{RVS}=10$–12
  (Appendix D, p. 18).
- The coolest stars can show unphysical RV variability from molecular bands (Sect. 6.3, p. 11).
  White dwarfs have no templates (Appendix B.1, p. 15).
- Select before downloading: use `has_epoch_rvs`, `expected_sig_to_noise` and `rv_invalid_reason`
  (Sect. 3, p. 3–4). Available epoch RVs need `has_epoch_rv` together with `external_apparent_grvs`
  $\le14$ (Sect. 3.2, p. 4). Official known issue: `all_source_flags.has_epoch_rv` is true for
  296 460 293 sources although epoch RVs exist for only about 40 million; filter with
  `all_source_rvs.external_apparent_grvs < 14`.
- Suggested uses: recombine epoch spectra with RVs from the NSS or variability tables; stack faint
  spectra across sources (13 692 078 epoch spectra of 639 181 sources reveal faint lines, Fig. E.1,
  p. 19); recover good RVs rejected by bit 9 or the hot-star bit (Sect. 7, p. 11–12).

## Extragalactic relevance

None stated in the paper. Our inference: because epoch spectra exist for sources to about
$G_{RVS}=16$ and stacking faint spectra is shown to work (Appendix E, p. 19), stacked spectra of faint
Magellanic stars could be built, but the paper does not do or discuss this.

## Where to look in the paper

- Table 1 (p. 2): counts. Fig. 1–2 (p. 4): S/N versus magnitude and temperature.
- Fig. 3–4 (p. 5): epochs per source and completeness. Fig. 8 (p. 6): hot-star offsets.
- Fig. 9 (p. 7): construction of the outlier flag. Fig. 11–12 (p. 9–10): epoch RVs versus magnitude.
- Fig. 15–17 (p. 10–11): accuracy, precision, z-scores, error distribution.
- Fig. C.1–C.3 (p. 17–18): example spectra and artefacts. Table G.1 (p. 20–21): columns used.

## Errata and open questions

- The RV uncertainty formula in Appendix B.3 (p. 16) has $\mathrm{RV}_{uncert}$ without a square; this
  looks dimensionally odd. The values of $A$ and $B$ are in the online documentation, Sect. 6.4.8.7.
- TodCor is said to explore double-lined spectra for $G<11$ (Appendix B.4, p. 16), while Sartoretti
  et al. 2026 give $G\le12$.
- The percentages in Table 2 (p. 9) use a different denominator from Table 3 of Sartoretti et al.
  2026 (outlier probability 43.913% versus 96.538%); do not mix them.
