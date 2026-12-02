# Spectroscopy

This page answers three questions: which spectroscopic products DR4 contains (RVS mean and epoch
spectra, radial velocities, line broadening, RV time-series statistics, BP/RP spectra), how good
they are, and how to select clean radial velocities. It is written for astronomers who use Gaia
radial velocities or spectra, including extragalactic users who want to know where the products
stop being usable. Jargon such as RVS, transit and DataLink is explained in the
[glossary](../glossary.md).

## In short

- The Radial Velocity Spectrometer (RVS) observed every source brighter than the on-board limit
  $G_\mathrm{RVS}^\mathrm{onboard}\simeq16.2$ at $R\simeq11\,500$ over 846–870 nm. DR4 processes
  about 27 billion CCD spectra and publishes the full pipeline output, including values flagged
  invalid ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), abstract, p. 1).
- Source radial velocities: 250 019 611 produced, 84 672 577 valid, with valid values to
  $G_\mathrm{RVS}^\mathrm{ext}\simeq16$, about two magnitudes fainter than DR3
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 1 and 4.5, p. 1, 6).
- Epoch (per-transit) RVs, $G_\mathrm{RVS}$, broadening velocities and spectra are published for the
  first time, through DataLink ([Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 1, p. 1).
- Invalid does not mean wrong: RVs are invalidated to favour purity and the underlying scores are
  published, so you can relax the cuts
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), App. E, p. 42).
- A clean RV sample is the content of `gaia_source` (valid and consolidated), equivalently
  `rv_invalid_reason` = 0 in `all_source_rvs`
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 10, p. 32).
- Epoch precision is better than 1 km/s to $G_\mathrm{RVS}=10$ and about 20 km/s at 14 mag;
  accuracy is below 50 m/s over most of the range
  ([Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 6.3, p. 10).
- The flag `has_epoch_rv` in `all_source_flags` is misleading
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- For BP/RP (XP) spectra there is no paper note yet; only the official row counts are given below.

## What is in the release

### Table names and counts

| Table | Access | Content | Rows or counts |
| --- | --- | --- | --- |
| `gaia_source` | TAP | Valid, consolidated `radial_velocity`, `vbroad`, `grvs_mag` | subset of 2,000,033,276 rows |
| `all_source_rvs` | TAP | All source RVS results, valid and invalid, with invalid-reason bits and time-series statistics | 312,247,580 |
| `all_source_flags` | TAP | `has_epoch_rv`, `has_epoch_rvs`, `has_rvs` and related flags | 2,793,009,568 |
| `rvs_mean_spectrum` | DataLink | Combined source spectra, rest frame | 250,022,127 (official count) |
| `rvs_epoch_spectrum` | DataLink | Epoch spectra, barycentric frame | 6,910,785,949 |
| `rvs_epoch_parameters_single` | DataLink | Epoch RV, `vbroad`, `grvs_mag`, flags | 1,349,351,185 epoch RVs |
| `rvs_epoch_parameters_double` | DataLink | Components of double-lined transits | 787,312 epochs |
| `rvs_two_body_orbit` | TAP | Systemic velocity and semi-amplitude of astrometric binaries | 638,966 |
| `rvs_transit_description` | TAP | Per-CCD-spectrum status and removal reason | not stated |

Sources: [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Table 9, p. 33;
[Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Table 1, p. 2;
[DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4) for the official row counts. The paper counts 250 022 156
combined spectra (Sect. 5.3, p. 12); the official table has 250,022,127 rows, a small difference
we cannot explain.

### Counts at each level

| Product | Produced | Valid | Magnitude limit ($G_\mathrm{RVS}^\mathrm{ext}$) |
| --- | --- | --- | --- |
| Source RV | 250 019 611 | 84 672 577 | valid to 16 |
| Source `grvs_mag` | 230 201 075 | 130 282 133 | valid to 16 |
| Source `vbroad` | 7 139 909 | 2 594 988 | computed to 12, valid to 11 |
| Epoch RV | 1 350 138 497 (40 528 415 sources) | 696 260 959 (29 956 949 sources) | computed to 14 |
| Epoch spectra | 6 910 785 949 (296 037 326 sources) | never invalidated | to about 16, some fainter |
| Combined spectra | about 250 million | never invalidated | to about 18 |

Sources: [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 4.5, p. 6 and Table 1, p. 6;
[Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 1, p. 1–2, and Table 1, p. 2.
About 40% of the combined and 83% of the epoch spectra have S/N < 1
([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 4.5, p. 6–7).

The key columns are `radial_velocity` (in `gaia_source`; `radial_velocity_single` in
`all_source_rvs`), `radial_velocity_error`, `rv_invalid_reason`, `rv_template_teff`,
`rv_single_outlier_probability`, `external_apparent_grvs`, `grvs_mag`, `vbroad`,
`fraction_emission_lines`, `rv_assumed_sb2` and `rvs_spec_sig_to_noise`
([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 3 and 5.3, p. 3, 12).

### Time-series statistics

For sources with $G_\mathrm{RVS}^\mathrm{ext}\lesssim14$, about 40 million, DR4 gives 47 statistical
parameters and two transit-level outlier flags in `all_source_rvs` and
`rvs_epoch_parameters_single`, in a regular and a robust version
([Lobel et al. 2026](../references/papers/lobel2026_rvs_time_series_statistics.md), Sect. 2, p. 2).
Counts include 40,005,978 sources with more than one valid RV transit, and 263,229,434 transits
(19.59%) with `rv_outlier_condition` ≥ 0.7 (Table E.4, p. 24). Sources with emission lines and
many double-lined transits are excluded (Sect. 2.4, p. 3).

### Line broadening

`vbroad` is deliberately not called $v\sin i$, since it includes macroturbulence, pulsation and
unresolved binarity. The validity limit moved from 12 mag in DR3 to 11 mag, and values below
4.5 km/s are invalidated per transit because the method does not resolve them
([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 8, p. 27–30).

### Emission-line stars and atmospheric parameters from RVS

- A neural network flags emission in RVS transits for sources with `external_apparent_grvs <= 13`;
  `fraction_emission_lines > 0.4` invalidates the RVs and leaves the mean spectrum in the barycentric frame.
  The RVS precision against SIMBAD is better than 85% above that fraction
  ([Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md), Sect. 2–2.2, p. 2–3).
  The BP/RP-based ESP-ELS classes are described in the same paper.
- GSP-Spec derives parameters and abundances from RVS spectra for 35,450,353 sources at S/N > 5
  ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 2.1, p. 2). Its
  tables, flags and quality samples are on the page on
  [astrophysical parameters](astrophysical_parameters.md).

### BP/RP (XP) spectra

BP/RP spectra are published as `xp_continuous_mean_spectrum` with 1,824,229,813 rows (22 TB) and
`xp_epoch_spectrum` with 121,070,897,406 rows (119 TB)
([DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4)). There is no local paper on their
processing. The BP/RP processing papers are listed as expected in 2027 on the
[DR4 papers page](https://www.cosmos.esa.int/web/gaia/dr4-papers).

## How the RVs were made

- Up to three CCD spectra per transit are cleaned, calibrated and combined into an epoch spectrum.
  Epoch RVs come from cross-correlation with synthetic templates: median of three methods for
  $G_\mathrm{RVS}^\mathrm{ext}\le11$, one method (RvFou) fainter
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 6.1.2, p. 15–16).
- The source RV is the median of epoch RVs for $G_\mathrm{RVS}^\mathrm{ext}\le11$ (Method 1) and the
  combination of epoch cross-correlation functions fainter (Method 2); a scan-angle model overrides
  it for about 6000 sources ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 6.2.1, p. 17–18).
- The published uncertainty is $\sigma_{V_R}=f_\mathrm{scale}\sqrt{(\sigma^\mathrm{raw}_{V_R})^2+0.112^2}$
  with $f_\mathrm{scale}=1$ to 11 mag, 1.3 from 11 to 14 mag, and a cubic in
  $G_\mathrm{RVS}^\mathrm{ext}$ beyond 14 (Eq. 8–9, Sect. 6.2.1, p. 18).
- A magnitude-dependent RV bias from charge transfer inefficiency is removed by shifting the CCD
  wavelength grids; the shift is stored in `rv_systematic_corr`
  ([Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), App. B.3, p. 16).
- Templates are chosen from stellar parameters in a literature compilation or Gaia DR3 products;
  14.5% of stars use defaults (5500 K, $\log g=4.5$, [Fe/H] = 0)
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), App. B, p. 37–38).

## How good are the numbers

| Quantity | Value | Source |
| --- | --- | --- |
| Epoch RV accuracy | below 50 m/s for most of the range | [Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 6.3, p. 10 |
| Epoch RV precision | better than 1 km/s to $G_\mathrm{RVS}=10$; about 20 km/s at 14 | same |
| Source RV precision at $G_\mathrm{RVS}^\mathrm{ext}\sim15.35$ | about 10 km/s, completeness about 35%, contamination at least 5% | [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), App. E, p. 42 |
| Outlier rate ($\lvert V_R\rvert>525$ km/s) | below about 1% to 14 mag; several tens of per cent near 16.5 | App. E, p. 41 |
| `grvs_mag` uncertainty | about 0.004 mag at $G\lesssim8$ to about 0.3 mag at 16 | Sect. 7.2.2, p. 26 |
| `grvs_mag` DR4 minus DR3 | +0.001 mag, scatter 0.012 mag ($G<12$) | Sect. 7.2.2, p. 27 |

The source RV precision and zero point as functions of magnitude and $T_\mathrm{eff}$ are shown only
in Fig. 6 of [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md) (p. 18),
and are discussed in a companion paper (Katz et al. 2026) that is not in this knowledge base.

:::{note}
Our reading of Fig. 6 by eye, not a number from the paper: for $3500<T_\mathrm{eff}\le6500$ K the median
published error is about 0.1–0.2 km/s at $G_\mathrm{RVS}^\mathrm{ext}<10$, about 1 km/s near 12 mag
and roughly 10 km/s near 16 mag.
:::

## How to select clean radial velocities

Source-level invalidation bits that matter most
([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Table 4, p. 20):

| Bit | Reason | Criterion |
| --- | --- | --- |
| 0 | `hot_star` | $G_\mathrm{RVS}^\mathrm{ext}\le12$ and `rv_template_teff` > 14500 K, or $G_\mathrm{RVS}^\mathrm{ext}>12$ and > 8500 K |
| 5 | `faint_star` | $G_\mathrm{RVS}^\mathrm{ext}>16$ |
| 20 | `template_mismatch` | UMAP, bright sample only |
| 23 | `outlier_probability` | `rv_single_outlier_probability` = 2, or above $1-0.5\,(G_\mathrm{RVS}^\mathrm{ext}-14)$, for $14<G_\mathrm{RVS}^\mathrm{ext}$ and 3700–6500 K |
| 26 | `no_outlier_probability` | faint source with `rv_template_teff` outside 3700–6500 K |

Epoch bit numbers differ from source bit numbers, so never reuse a mask between the two tables
([Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 5, p. 6–8).

## Caveats

:::{warning}
`all_source_flags.has_epoch_rv` is true for 296,460,293 sources, but only about 40 million have
epoch RVs. Filter with `all_source_rvs.external_apparent_grvs < 14`
([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues);
[Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Table 9, p. 33).
:::

- For $G_\mathrm{RVS}^\mathrm{ext}>14$ a valid RV needs a template temperature of 3700–6500 K; outside
  that range all velocities were invalidated
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Table G.1, p. 44).
- `rv_assumed_sb2` is sometimes spurious, notably for large-amplitude pulsators such as RR Lyrae; no
  combined spectrum or RV exists for assumed SB2 stars
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 6.1.1, p. 15).
- Flags for assumed SB2 sources with mixed transits are inconsistent for 36 679 stars; also consult the
  source `rv_invalid_reason` ([Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 5, p. 6).
- Faint hot stars with a single epoch have no epoch spectrum in the archive
  ([Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md), Sect. 4.4, p. 6).
- Source `grvs_mag_error` for $G_\mathrm{RVS}^\mathrm{ext}>14$ has a coding error and is slightly
  underestimated; `grvs_mag_mad` is not normalised by 1.4826
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 7, p. 23–25).
- Spectra: continuum undulations in faint spectra, residual cosmic rays and a wrong rest-frame shift
  when the RV is wrong (flag `invalid_radial_velocity`); recombine the epoch spectra instead
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 5.4, p. 13).
- The RVS is slitless, so crowding contaminates spectra: 21% of all CCD spectra could not be
  deblended, and DR3 completeness was 25–30% in the densest bulge fields
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 2, p. 2).
- Time-series statistics: very large robust amplitudes at $G_\mathrm{RVS}^\mathrm{ext}\ge13$ need
  caution, and the `rv_mean` of an SB1 is not its systemic velocity
  ([Lobel et al. 2026](../references/papers/lobel2026_rvs_time_series_statistics.md), Sect. 4, p. 15; Sect. 2.4.1, p. 4).
- Extragalactic use: the papers do not discuss galaxies, quasars or M31/M33. The Magellanic Clouds
  appear in the sky map of the median RV even for invalid RVs, and the bad-CCF filter affected about 60
  LMC stars ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 6.2.3 and App. D.2, p. 19, 41).
  See [Local Group](../extragalactic/local_group.md) and [crowded fields](crowded_fields.md).

:::{note}
Our inference: at $14<G_\mathrm{RVS}^\mathrm{ext}\le16$ only cool giants can pass the template and outlier
cuts, and blue supergiants fainter than $G_\mathrm{RVS}^\mathrm{ext}=12$ fail the 8500 K hot-star cut.
Whether Magellanic stars with default templates are biased is not stated in the papers.
:::

## Recommended practice

Default: start from `gaia_source`. For a more complete sample, keep rows of `all_source_rvs` whose only
set bit you chose to bypass. Epoch spectra can be assessed before download with `has_epoch_rvs`
(1 for $G_\mathrm{RVS}^\mathrm{ext}>14$, 2 for 12–14, 3 for $\le12$) and `has_rvs` (1, 2, 3 for combined
S/N below 1, 1–3.5, at least 3.5) ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 9, p. 31).

The retention rule for the faint outlier cut is
`rv_single_outlier_probability <= 1 - 0.5*(external_apparent_grvs - 14)` for
$14<G_\mathrm{RVS}^\mathrm{ext}\le16$ ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), App. E, p. 42).

:::{tip}
Our suggestion, untested: to relax only the outlier cut, accept rows whose only set bit is bit 23
($2^{23}=8388608$) and apply your own threshold.

```sql
SELECT source_id, radial_velocity_single, radial_velocity_single_error,
       rv_single_outlier_probability, external_apparent_grvs, rv_template_teff
FROM gaiadr4.all_source_rvs
WHERE (rv_invalid_reason = 0 OR rv_invalid_reason = 8388608)
  AND rv_single_outlier_probability <= 0.5
  AND external_apparent_grvs <= 16
```
:::

For RV variability, start from the robust parameters; this query is the paper's own example
([Lobel et al. 2026](../references/papers/lobel2026_rvs_time_series_statistics.md), Sect. 2.3, p. 3),
with the paper's placeholder schema `GACSDR4TABLE` replaced by the archive schema `gaiadr4`:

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

The query uses `grvs_mag_is_valid`, which is not in the paper's parameter tables; check the data model.

## What changed since DR3

- DR3: 34 million RVs to $G_\mathrm{RVS}=14$ from 34 months, and a first subset of spectra; DR4 has 66 months, a
  FAINT mode to 16 mag, epoch products and all spectra
  ([Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 1, p. 1; App. A.7, p. 37).
- Invalid values are published with a flag; DR3 removed them.
- Machine-learning outlier probability and UMAP cleaning are new, as is the line integral analysis of
  astrometric binaries (`rvs_two_body_orbit`; [Bashi et al. 2026](../references/papers/bashi2026_line_integral_binaries.md),
  abstract, p. 1), and robust time-series parameters ([Lobel et al. 2026](../references/papers/lobel2026_rvs_time_series_statistics.md), Sect. 2, p. 2).
  See [non-single stars](non_single_stars.md).

## Open questions

- Source-RV precision and zero point versus magnitude and temperature as numbers (Katz et al. 2026) and any
  recommended RV zero-point correction are not given in the notes used here.
- The bulk download route and total volume of the RVS DataLink products are not stated; see
  [data access](../release/data_access.md).
- Whether galaxies or quasars receive RVS products is not stated.
- The BP/RP spectra await their 2027 papers.

## Sources

- [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md): RVS products overview.
- [Blomme et al. 2026](../references/papers/blomme2026_epoch_rvs.md): epoch spectra and RVs.
- [Bashi et al. 2026](../references/papers/bashi2026_line_integral_binaries.md): line integral analysis.
- [Lobel et al. 2026](../references/papers/lobel2026_rvs_time_series_statistics.md): time-series statistics.
- [Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md): GSP-Spec.
- [Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md): emission-line stars.
- [Gaia DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4), [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues),
  [DR4 papers](https://www.cosmos.esa.int/web/gaia/dr4-papers).
