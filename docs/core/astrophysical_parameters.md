# Astrophysical parameters

This page answers which astrophysical parameters (APs) Gaia DR4 provides, which Apsis module
produces each, how good they are, and how to select a clean sample. It is for researchers who
want stellar properties, classifications or extinction from the archive and need to know which
table and which quality fields to use. The galaxy and quasar products are only summarised here;
see [Galaxy and quasar candidates](../extragalactic/galaxy_quasar_candidates.md).

## In short

- Apsis (Astrophysical Parameters Inference System, DPAC Coordination Unit 8) has 14 modules and
  publishes 23 tables; the eight new source-based tables replace the two AP tables of DR3
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 3.1, p. 5).
- `ap_class` has 1,791,382,242 rows (official count, [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4));
  the paper quotes 1.8 billion classified sources
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 2.1.1, p. 3).
- GSP-Phot covers one billion stars with $G<20$ (480 million in DR3), GSP-Spec 36 million stars
  with $G<15.3$ (6 million in DR3)
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 3.2, p. 5).
- GSP-Spec calibrated parameters are within about 50 K in $T_\mathrm{eff}$, 0.12 dex in $\log g$
  and 0.05 dex in $[\mathrm{M/H}]$ of the literature
  ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 6, p. 11).
- Stellar APs assume a single, normal star. Check variability, binarity and the extragalactic
  class probabilities before trusting them
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 5.1, p. 17–18).
- Filter GSP-Phot and FLAME results on `logposterior_gspphot` (about $-15000$, or $-10000$ to be
  conservative) to remove convergence failures
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 5.2, p. 18).
- The official known issues list 71,213 sources with incorrect astrophysical parameters in
  `gaia_source` and wrong time stamps in `ap_xp_epoch` and `ap_rvs_epoch`
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- "UCD" in Apsis means ultracool dwarf, not ultra-compact dwarf galaxy
  ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md)).

## What is in the release

### Modules

Counts and limits are from Table 2 of the paper
([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Table 2, p. 3);
"rows" are approximate numbers of results.

| Module | Gives | Table | Rows | Limit |
| --- | --- | --- | --- | --- |
| DSC | Star, galaxy, quasar probabilities and labels | `ap_class`, `ap_class_ir` | 1.8 billion | $G<21$ |
| UCA | Unsupervised SOM class label from XP | `ap_class` | 1.26 billion | $G<21$ |
| OA | Characterises DSC and UCA outliers | `ap_class` | 139 million | $G<21$ |
| UGC | Galaxy redshift | `galaxy_candidates` | 6.4 million | $G<21.5$ |
| QSOC | Quasar redshift | `qso_candidates` | 4.7 million in the text, "6" in Table 2 | $G<21$ |
| GSP-Phot | $T_\mathrm{eff}$, $\log g$, $[\mathrm{M/H}]$, distance, extinction | `ap_xp`, `ap_xp_supp` | about 1 billion | $G<20$ |
| GSP-Spec | $T_\mathrm{eff}$, $\log g$, $[\mathrm{M/H}]$, $[\alpha/\mathrm{Fe}]$, abundances | `ap_rvs`, `ap_chem` | 36 million; 3.3 million with abundances | $G<15.3$ |
| FLAME | Luminosity, radius, mass, age, evolutionary stage | `ap_xp`, `ap_rvs` | 527 million from GSP-Phot, 30 million from GSP-Spec | $G<19$, $G<15$ |
| ESP-ELS | Spectral type, H$\alpha$ pseudo-equivalent width, emission-line class | `ap_xp`, `ap_emission` | 334 million spectral types, 343 million H$\alpha$ | $G<18.3$ |
| ESP-HS | Hot-star $T_\mathrm{eff}$, $\log g$, $v\sin i$, extinction | `ap_hot` | 13 million | $G<18.3$ |
| ESP-CS | Chromospheric activity, T Tauri accretion | `ap_emission` | 2 million (RVS), 32 million (XP) | $G<18.3$ |
| ESP-UCD | Ultracool-dwarf $T_\mathrm{eff}$ and youth index | `ap_xp`, `ap_xp_epoch` | see open questions | $G<21$ |
| TGE | 2D total Galactic extinction map | `total_galactic_extinction_map`, `_opt` | HEALPix levels 6–11 | $G<19$ |
| DIB-Spec | Diffuse interstellar band map | `interstellar_medium_params`, `interstellar_medium_spectra` | map | $G<16$ |

The Multiple Source Classifier (MSC) of DR3 is discontinued and its tables are not in DR4
([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 3.1, p. 5).
Epoch products are `ap_xp_epoch` (8796 ultracool dwarfs) and `ap_rvs_epoch` (over 8000 Cepheids
and RR Lyrae); `mcmc_samples_gsp_phot` holds 100 posterior samples per source
([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 3.5 and 4.4.1, p. 7, 13).

### Naming and `gaia_source`

Field names are `<parameter>_<module>`, with optional suffixes `_lower`, `_upper`,
`_uncertainty`, `_calib`, `_spec`, `_model`, for example `teff_gspphot`, `mh_gspspec_calib`,
`lum_flame` ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.1, p. 8).
`gaia_source` is now a consolidated table: its `teff`, `logg` and `mh` come from GSP-Phot,
GSP-Spec, ESP-UCD, ESP-CS or ESP-HS according to a decision tree, with `ap_origin` giving the
source table and `extinction_origin` the origin of `ag` and `ebpminrp`. RR Lyrae take the
metallicity of the variability analysis
([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 3.3, p. 5; Fig. A.1, p. 25).

:::{note}
Our inference: always read `ap_origin` before comparing `teff` across sources in `gaia_source`,
because neighbouring sources may come from different modules with different systematics. For
studies that need one method everywhere, query the module table (`ap_xp` or `ap_rvs`) directly.
:::

## What changed since DR3

| Aspect | DR3 | DR4 | Source |
| --- | --- | --- | --- |
| Data span | 34 months | 66 months | [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 1, p. 1 |
| AP tables | `astrophysical_parameters`, `astrophysical_parameters_supp` | Eight new tables by content | Sect. 3.1, p. 5 |
| DSC classes | Star, binary, white dwarf, galaxy, quasar; three classifiers | Star, galaxy, quasar; six classifiers | Sect. 3.4, p. 5 |
| GSP-Phot | 480 million stars | About one billion; extra bands, mass, age | Sect. 3.2 and 3.4, p. 5 |
| GSP-Spec | 6 million stars | 36 million; 21 species, eight new (Na, Al, P, Cl, K, Sr, Sm, Hf) | Sect. 3.2 and 3.4, p. 5, 7 |
| FLAME | Strong solar-metallicity prior | No such prior; model values published as quality indicators | Sect. 3.4, p. 6 |
| New modules | | UCA; epoch products; ESP-UCD youth index; TGE up to HEALPix 11 | Sect. 3.4–3.5, p. 5–7 |

GSP-Spec analyses the stacked spectra of 35,450,353 sources, every spectrum with S/N above 5,
against S/N above 20 and 5.6 million sources in DR3
([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 2.1, p. 2).

## How good are they?

The paper does not give global accuracy figures; validation is in Heiter et al. (2026) and in
module papers. Numbers available in our notes:

| Product | Result | Source |
| --- | --- | --- |
| GSP-Spec, calibrated | Median deviation from the literature about 50 K ($T_\mathrm{eff}$), 0.12 dex ($\log g$), 0.05 dex ($[\mathrm{M/H}]$, $[\alpha/\mathrm{Fe}]$); precision about 2 times better than DR3 (3 times for $[\alpha/\mathrm{Fe}]$) | [Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 6, p. 11–12 |
| GSP-Spec $\log g$ | Offset against APOKASC-3 improves from $-0.22$ to $-0.03$ dex | App. B, p. 17 |
| ESP-ELS H$\alpha$ | Threshold $P(\mathrm{H}\alpha)=0.90$ gives 99% internal precision; pEW detection limit about $-0.5$ nm (A, B, O) and $-1$ nm (cooler) | [Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md), Sect. 3.3 and 5.2, p. 5, 9 |
| RVS emission flag | Precision above 85% for `fraction_emission_lines` above 0.4 | Sect. 2.2, p. 3 |
| QSOC | 76.7% with $\lvert\Delta z\rvert<0.1$ against Milliquas (91.3% at $G<20$) | [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.3, p. 10 |
| Solar analogues | 12,832 candidates match the RVS spectrum of 18 Sco | Sect. 6.1, p. 19 |

For GSP-Spec the quality samples are General (32,130,497 stars), Medium (9,503,176) and High
(4,674,293)
([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 4.1, p. 6–7).

## How to select a clean sample

### Generic rules

- Read the flags and quality fields of each module; results in poor parameter regions may have
  been removed, so gaps exist
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 5, p. 17).
- Check the input quality: `rvs_spec_sig_to_noise`, `phot_g_mean_flux_over_error`, and the
  variability and non-single-star flags. White dwarfs, binaries and variables return unreliable
  values (Sect. 5.1, p. 17–18).
- Reject extragalactic interlopers with `qso_candidates`, `galaxy_candidates` or the
  extragalactic probabilities in `ap_class` (Sect. 5.1, p. 18).
- Crowded regions are contaminated; see [Crowded fields](crowded_fields.md).

### Quality selections quoted in the sources

| Module | Selection | Source |
| --- | --- | --- |
| GSP-Phot, FLAME | `logposterior_gspphot` above about $-15000$ (or $-10000$) | [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 5.2, p. 18 |
| FLAME | `flags_flame LIKE '0___'` (input data quality only) | Sect. 4.4.1, p. 13 |
| GSP-Spec | First 12 parameter flags (positions 0–11) equal to zero: 35.8 to 3.2 million stars | [Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 5.3, p. 11 |
| GSP-Spec abundances | `XUpLim` and `XUncer` at most 1; care for $Z>38$ | Sect. 5.3, p. 11 |
| ESP-HS | `flags_esphs` 0 or 1 | [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.4.3, p. 15 |
| ESP-ELS | `ew_espels_halpha_probability` above 0.9; class label quality `flags_espels_classlabel` 2 or lower | [Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md), Sect. 3.3 and 5.3.2, p. 5, 9–10 |
| ESP-UCD | `flags_espucd` 0 best; 3 is highly contaminated, kept for completeness | [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.4.1, p. 14 |

The General GSP-Spec sample, verbatim from the paper
([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), App. D, p. 20):

```sql
select source_id from gaiadr4.ap_rvs
where (mh_gspspec_calib<=0.75) AND
((logg_gspspec_calib>=3.6) OR
(teff_gspspec_calib>=4150) OR
((logg_gspspec_calib<= 2.4) AND
(teff_gspspec_calib>=3800 )))
```

Solar analogues, as selected in
[Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md) (Sect. 6.1, p. 19), then restricted to the high-quality sample:

```sql
phot_g_mean_mag < 16
AND parallax / parallax_error > 20
AND ABS(teff_gspspec_calib - 5772) < 100
AND ABS(logg_gspspec_calib - 4.44) < 0.25
AND ABS(mh_gspspec_calib - 0.0) < 0.2
AND ABS(mass_flame_spec - 1.0) < 0.05
AND ABS(radius_flame_spec - 1.0) < 0.2
```

:::{tip}
Our suggestion: a first-pass clean stellar sample from XP is `logposterior_gspphot > -10000`
and `flags_flame LIKE '0___'`, with the source absent from `qso_candidates` and `galaxy_candidates`.
Both cuts come from the paper; the combination is ours and has not been validated.
:::

## Caveats

:::{warning}
GSP-Phot gives unexpectedly high $A_G$ for some nearby stars (distances seem unaffected), and
some high-extinction regions in the second quadrant show metallicities correlated with extinction.
Below 3000 K, RVS spectra carry little information on $[\mathrm{M/H}]$ and $\log g$
([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 5.2, p. 18).
:::

- The time stamps in `ap_xp_epoch` and `ap_rvs_epoch` are on-board mission time in nanoseconds,
  not TCB days since 2010; `ew_halpha` and `ew_halpha_uncertainty` in `ap_xp_epoch` (data-model names `ew_espucd_halpha` and
  `ew_espucd_halpha_uncertainty`) are zero;
  calibrated GSP-Spec abundances remain when the raw value was removed, so require the raw value;
  some sources are missing from `ap_emission` and a complementary dataset exists
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 5.3, p. 18;
  [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The ESP-ELS pre-selection based on DSC wrongly removed some emission-line stars. A
  supplementary run of 77,437 objects (3035 flagged) is published separately
  ([Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md), Sect. 4, p. 5).
- Emission-line classes are contaminated: carbon stars among RVS flags, long-period variables
  among Herbig candidates. $R_\alpha$ is reliable only above 5000 K
  ([Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md), Sect. 5.3 and 6, p. 9–12).
- GSP-Spec: calibration is always required; check `loggCalibFlag` before using calibrated $\log g$;
  the scanning law causes arc-shaped $[\alpha/\mathrm{Fe}]$ features near the ecliptic poles
  ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), Sect. 4.1 and 5.3, p. 8, 11).
- The Apsis modules used non-final parallax bias and passbands
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 2.2, p. 4).
- Ultracool dwarfs: the faintest have only two-parameter astrometry, so `teff_espucd` may be the
  only parameter
  ([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 8.1, p. 19–20).

## Extragalactic modules in brief

DSC, UCA, OA, UGC and QSOC classify and give redshifts, but they are not stellar parameters.
Key points, with details on the linked page:

- DSC has six classifiers; Combmod favours completeness and Combmod-alpha purity. The paper gives
  no purity or completeness figure
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.1, p. 8).
- UGC redshifts reach $z=0.6$ with 95% intervals and exclude the Magellanic Clouds and M31;
  QSOC covers $0<z<6.3891$
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.3, p. 9–10).
- The joint DSC label is named `classlabel_dsc_joint` in the official data model; the paper
  writes `classlabel_joint`.

See [Galaxy and quasar candidates](../extragalactic/galaxy_quasar_candidates.md) and
[Variable AGN](../extragalactic/variable_agn.md).

## Open questions

- The ESP-UCD row count: Table 2 gives 0.1 million, while the text mentions about 1.7 million
  ultracool dwarfs in `ap_xp`
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Table 2, p. 3; Sect. 4.4.1, p. 14).
- The QSOC count (4.7 million against "6") and the infrared survey behind `ap_class_ir` are not
  settled by the paper.
- GSP-Spec source counts differ across sections (35.45 to 35.8 million)
  ([Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md), errata section).
- The Apsis validation paper (Heiter et al. 2026) is not among the notes, so global precision
  figures for GSP-Phot and FLAME are missing here.

## Sources

- [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md)
- [Frémat et al. 2026](../references/papers/fremat2026_emission_line_stars.md)
- [Palicio et al. 2026](../references/papers/palicio2026_gsp_spec.md)
- [Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md)
- [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) and
  [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)
