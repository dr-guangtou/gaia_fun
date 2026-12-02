# Lobel et al. 2026: radial velocity, line broadening and RVS magnitude time-series statistics

| Item | Value |
| --- | --- |
| Citation | Lobel, A., Benson, K., Guy, L., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4: Statistical parameters for radial velocity, line broadening, and RVS magnitude time series |
| DOI | [10.1051/0004-6361/202662630](https://doi.org/10.1051/0004-6361/202662630) |
| Local copy | `aa62630-26.pdf`, 24 pages, accepted 2026-11-06 |
| Bibliography key | `lobel2026_rvs_time_series_statistics` |
| Topics | RVS time series, radial velocity variability, outlier transits |
| Used on | [Spectroscopy](../../core/spectroscopy.md) |

## What the paper delivers

The paper documents the non-constancy detection (NCD) module, which runs at the end of the CU6 spectroscopic processing and summarises the transit time series of radial velocity (RV), RVS magnitude ($G_\mathrm{RVS}$) and line broadening (`vbroad`) per source, in a regular and a robust version (Sect. 2, p. 2). Robust values are computed after rejecting outlier transits. DR4 offers 47 statistical parameters and two transit-level outlier flags for sources with external RVS magnitude $G^\mathrm{ext}_\mathrm{RVS}\lesssim 14$, about 40 million sources (Sect. 2, p. 2). The authors call it "a processing paper rather than a performance verification paper" (Sect. 2.4, p. 3).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `all_source_rvs` | Source-level statistics, for `external_apparent_grvs` ≤ 14.0 mag | Table E.4 notes, p. 24 |
| `rvs_epoch_parameters_single` | Transit-level `rv_outlier_condition`, `outlier_status`, `radial_velocity_error`, `transit_id` | Sect. 3.1.2–3.1.3, p. 12–13 |

Parameters (Tables 1–3, p. 7–8):

- RV regular (18): `rv_nb_stat_transits`, `rv_time_duration`, `rv_min`, `rv_max`, `rv_amplitude`, `rv_mean`, `rv_median`, `rv_mean_of_errors`, `rv_mad`, `rv_std_dev`, `rv_skewness`, `rv_kurtosis`, `rv_abbe_value`, `rv_interquartile_range`, `rv_uwe`, `rv_pc05`, `rv_pc95`, `rv_mean_ccf_max`.
- RV robust (14): `rv_nb_stat_transits_robust`, `rv_chisq_pvalue`, `rv_min_robust`, `rv_max_robust`, `rv_amplitude_robust`, `rv_mean_robust`, `rv_median_robust`, `rv_mean_of_errors_robust`, `rv_std_dev_robust`, `rv_interquartile_range_robust`, `rv_uwe_robust`, `rv_pc05_robust`, `rv_pc95_robust`, `rv_mean_ccf_max_robust`.
- $G_\mathrm{RVS}$: `grvs_mag_nb_transits`, `grvs_mag_mean`, `grvs_mag_median`, `grvs_mag_mad`, `grvs_mag_std_dev`, `grvs_mag_pc05`, `grvs_mag_pc95`, plus robust `grvs_mag_nb_stat_transits_robust`, `grvs_mag_amplitude_robust`.
- `vbroad`: `vbroad_nb_transits`, `vbroad_mean`, `vbroad_mad`, `vbroad_std_dev`, `vbroad_pc05`, `vbroad_pc95`.

Counts (Table E.4, p. 24): 40,005,978 sources with more than one valid RV transit and 1,343,407,434 transits; 39,862,166 sources with robust RV values; 263,229,434 transits (19.59%) with `rv_outlier_condition` ≥ 0.7; 36,695,636 sources and 942,916,444 transits for $G_\mathrm{RVS}$; 7,139,909 sources and 118,766,120 transits for `vbroad`. Sources with emission lines and many double-lined binaries (SB2 in at least ten epoch spectra) are excluded (Sect. 2.4, p. 3). `vbroad` statistics exist only for brighter sources, about $G^\mathrm{ext}_\mathrm{RVS}<12$ (Sect. 2.4, p. 3; Sect. 2.4.3, p. 6–7).

New compared with DR3: a consistent robust parameter set for all bright RVS sources (Sect. 2, p. 2), and a transit-outlier method that uses cross-correlation-function (CCF) quality, because the DR3 IQR-only rejection worked only for stars brighter than about 12 mag (Sect. 3.1, p. 12).

## Method

- IQR fences: transits outside $Q_1-3\,\mathrm{IQR}$ to $Q_3+3\,\mathrm{IQR}$ are outliers; for the CCF maximum a lower fence with $k=1.1$ is used (Sect. 3.1, p. 11–12).
- Eight transit properties (Table E.1, p. 23) are combined into 16 integer cases, converted to `rv_outlier_condition` values between 0.7 and 1, with 0 meaning not an outlier (Sect. 3.1.2, p. 12). Examples: transit RV differing from the robust median by more than 350 km s⁻¹; CcfMax below 0.15.
- `outlier_status` takes values −1 to 15 and is not a bit flag (Table E.3, p. 23; Sect. 3.1.3, p. 13).
- The constancy test uses weights $1/\sigma_j^2$ with `radial_velocity_error`; `rv_chisq_pvalue` is the probability of a chi-squared at least as large under a constant RV, floored at $10^{-16}$ (Sect. 2.5.1, p. 9). `rv_mad` and `vbroad_mad` are scaled by 1.4826 (Sect. 2.1, p. 2).
- Robust RV amplitudes cannot exceed 700 km s⁻¹ because transits beyond ±350 km s⁻¹ of the mean are flagged (Sect. 2.4.1, p. 5).

## Results and validation

- P-values: about 21.99 million sources have P ≈ 0, 8.60 million have non-zero P < 0.05 (candidate RV-variables, including about 1.4 million known non-single stars); 7.61 million (about 43% of 17.77 million with P > 0) have `rv_nb_stat_transits_robust` ≥ 10 and 0 < P ≤ 0.05 (Sect. 2.5.1, p. 9).
- Example sources: Cepheid V737 Cen, `rv_amplitude_robust` = 22.73 km s⁻¹ (Sect. 2.4.2, p. 6); Mira RS Cyg, 18.38 km s⁻¹ (Sect. 2.4.3, p. 7); eclipsing SB1 AI Cep, 495.31 km s⁻¹ and K = 228.3 km s⁻¹; exoplanet host CS Pyx, K = 327 m s⁻¹ (Sect. 3.2.1, p. 14–15); ellipsoidal 7 Lyn (Sect. 3.2.2, p. 15–16).
- The ADQL example returns 3484 low-amplitude RV-variable sources; 14 G/F dwarfs gave well-converged orbits with 300 < K < 900 m s⁻¹ (Sect. 3.2.1, p. 14).

## Caveats and usage advice

> "For most variability studies, we recommend beginning with the robust parameters, in particular rv_chisq_pvalue, rv_amplitude_robust, rv_nb_stat_transits_robust, rv_mean_of_errors_robust." (Sect. 2.3, p. 3)

The number of transits, the mean transit uncertainty and the outlier flags should always be checked first (Sect. 2.3, p. 3). The paper's example query (Sect. 2.3, p. 3), with its placeholder schema `GACSDR4TABLE` replaced by the archive schema `gaiadr4`:

```sql
SELECT source_id, external_apparent_grvs,
rv_nb_stat_transits, rv_mean, rv_median,
rv_nb_stat_transits_robust, rv_mean_robust,
rv_amplitude_robust, rv_chisq_pvalue,
rv_mean_of_errors_robust, grvs_mag_mean,
grvs_mag_nb_stat_transits_robust,
grvs_mag_is_valid, grvs_mag_amplitude_robust
FROM gaiadr4.all_source_rvs
WHERE external_apparent_grvs <= 10.0
AND rv_median IS NOT NULL
AND rv_chisq_pvalue < 0.0001
AND rv_nb_stat_transits_robust >= 50
AND rv_amplitude_robust < 2
```

- Reliability falls toward faint sources: very large `rv_amplitude_robust` for $G^\mathrm{ext}_\mathrm{RVS}\ge 13$ mag needs caution; M-type stars give multimodal RV series from template mismatch; if more than about 70% of transits are outliers the remaining ones are suboptimal (Sect. 4, p. 15).
- The excess at $P\le10^{-16}$ at faint magnitudes is not evidence of intrinsic variability, because transit uncertainties are underestimated (Sect. 2.5.1, p. 9).
- A P < 0.05 selection lets about 5% of truly constant sources in (Sect. 2.5.1, p. 9). `rv_mean_ccf_max` below about 0.1 calls for a closer look at the series (App. D, p. 22).
- `rv_mean` of an SB1 is not its systemic velocity; NCD gives no periods or orbits (Sect. 2.4.1, p. 4).

## Extragalactic relevance

None stated in the paper beyond the Large Magellanic Cloud: a density enhancement of the median RV near +300 km s⁻¹ is due to LMC stars, and the robust statistics are being used for LMC velocity-structure work in other DR4 papers (Sect. 2.4.1, p. 4–5). Our inference: the statistics cover only sources with $G^\mathrm{ext}_\mathrm{RVS}\le 14$, so they cannot help vet faint compact extragalactic objects.

## Where to look in the paper

- Fig. 1–4 (p. 4–6): transit numbers, median RV, extrema and amplitude, regular versus robust.
- Fig. 9–11 (p. 10–11): P-value distributions and RV amplitude versus errors.
- Fig. 13–15 (p. 13–14): outlier transits. Fig. 16–17 (p. 14–16): orbit examples.
- Tables 1–4 (p. 7–8); Tables E.1–E.4 (p. 23–24); Appendices A–D (p. 18–22).

## Errata and open questions

- The text names both `all_source_rvs` (Sect. 2.3, p. 3) and `gaia_source_rvs` (Sect. 3.2.1, p. 14) as the table; the first agrees with Table E.4.
- `rv_stat_nb_transits_robust` (Sect. 3.2.1, p. 14) is a typo for `rv_nb_stat_transits_robust`.
- `grvs_mag_is_valid` appears in the query but not in Table 2.
- Table E.4 lists more robust $G_\mathrm{RVS}$ sources (36,925,356) than parent sources (36,695,636) (p. 24).
- 15 values "from 0.7 to 1 in steps of 0.02" is arithmetically inconsistent with 16 integer cases (Sect. 3.1.2, p. 12).
