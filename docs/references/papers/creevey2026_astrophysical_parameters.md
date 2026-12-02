# Creevey et al. 2026: the astrophysical parameters (Apsis)

| Item | Value |
| --- | --- |
| Citation | Creevey, O. L., Andrae, R., Baudeau, N., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4: The astrophysical parameters |
| DOI | [10.1051/0004-6361/202663161](https://doi.org/10.1051/0004-6361/202663161) |
| Local copy | `aa63161-26.pdf`, 25 pages, manuscript dated 2026-11-17 |
| Bibliography key | `creevey2026_astrophysical_parameters` |
| Topics | Apsis, source classification, galaxy and quasar redshifts, stellar parameters, extinction |
| Used on | [Astrophysical parameters](../../core/astrophysical_parameters.md), [Galaxy and quasar candidates](../../extragalactic/galaxy_quasar_candidates.md) |

## What the paper delivers

The paper describes the output of the Astrophysical ParameterS Inference System (Apsis) of DPAC
Coordination Unit 8 in Gaia DR4, which is based on 66 months of data instead of the 34 months
of DR3 (Sect. 1, p. 1). Apsis has 14 modules and its results are in 23 archive tables (Sect. 2.1,
p. 2; Sect. 4, p. 7). The abstract lists two billion source classifications with probabilities
for galaxies and quasars, several million galaxy and quasar redshifts, up to one billion stellar
parameter sets, several hundred million emission-line and activity indicators, abundances for
several million stars, star-by-star extinction, a 2D total Galactic extinction map and a 3D
diffuse interstellar band (DIB) map (abstract, p. 1). The paper is descriptive. Scientific
validation is in Heiter et al. (2026), and the Discrete Source Classifier (DSC) is described in
Jamal et al. (2026) (Sect. 1, p. 2; Sect. 2.1.1, p. 3).

## Data products

### All tables

All names carry the prefix `gaiadr4.` (Table 3 notes, p. 6). "New" means new compared with DR3.

| Table | Content | Source |
| --- | --- | --- |
| `ap_class` (new) | DSC class probabilities and labels, UCA and OA labels | Table 3, p. 6; Sect. 4.2.1, p. 8 |
| `ap_class_ir` (new) | The same DSC outputs using additional infrared data | Sect. 4.2.1, p. 8 |
| `ap_xp` (new) | GSP-Phot, FLAME, ESP-ELS and ESP-UCD results from XP spectra, about one billion rows | Sect. 4.4.1, p. 13 |
| `ap_xp_supp` (new) | GSP-Phot results for each stellar library (MARCS, A, OB) | Sect. 4.4.1, p. 13 |
| `ap_rvs` (new) | GSP-Spec and FLAME results from RVS spectra | Sect. 4.4.2, p. 15 |
| `ap_hot` (new) | ESP-HS parameters for $7500<T_\mathrm{eff}<50000$ K | Sect. 4.4.3, p. 15 |
| `ap_emission` (new) | ESP-ELS classes and ESP-CS activity and accretion | Sect. 4.4.4, p. 15–16 |
| `ap_chem` (new) | GSP-Spec abundances, up to about 3.3 million stars | Sect. 4.4.5, p. 16 |
| `ap_xp_epoch`, `ap_rvs_epoch` (new) | Epoch time series for 8796 ultra-cool dwarfs and over 8000 Cepheids and RR Lyrae | Sect. 3.5, p. 7 |
| `mcmc_samples_gsp_phot` | 100 thinned MCMC samples per source (datalink) | Sect. 4.4.1, p. 13 |
| `oa_neuron_information`, `oa_neuron_xp_spectra` | Outlier-analysis SOM and prototype spectra | Sect. 4.2.2, p. 9 |
| `uca_neuron_information`, `uca_neuron_xp_spectra` (new) | Pre-trained SOMs of stars, galaxies and quasars | Sect. 4.2.2, p. 9 |
| `total_galactic_extinction_map`, `total_galactic_extinction_map_opt` | HEALPix levels 6–11, and an optimum variable-resolution map at level 9 | Sect. 4.3.1, p. 12–13 |
| `interstellar_medium_params`, `interstellar_medium_spectra` | DIB parameters and stacked spectra (first released in the Focused Product Release) | Sect. 4.3.2, p. 13 |
| `gaia_source`, `galaxy_candidates`, `qso_candidates` | Tables shared with other DPAC units; `gaia_source` is now a consolidated table | Table 3, p. 6; Sect. 3.3, p. 5 |
| `grav_lens_redshift` (new) | Galaxy and quasar redshifts of gravitational-lens candidates | Table 3, p. 6 |
| `training_sources_dsc`, `training_sources_uca_oa` | Training sets, queryable in the archive | Sect. 5.5, p. 19 |

The eight new one-dimensional tables replace `astrophysical_parameters` and
`astrophysical_parameters_supp` of DR3. The tables of the Multiple Source Classifier are no longer
published (Sect. 3.1, p. 5). Field names follow `<parameter>_<module>`, optionally followed by
`_upper`, `_lower`, `_uncertainty`, `_calib`, `_spec`, `_model` or `_epoch`, for example
`classlabel_dsc`, `redshift_qsoc`, `teff_gspspec_calib` (Sect. 4.1, p. 8).

### Extragalactic modules

Module sizes and limits (Table 2, p. 3):

| Module | Product | Rows (millions) | $G$ limit | Method |
| --- | --- | --- | --- | --- |
| DSC | Star, galaxy, quasar probabilities | 1800 | < 21 | Neural networks (MLP) and combined classifiers |
| UCA | Unsupervised class label | 1258 | < 21 | Self-organising maps on XP |
| OA | Outlier characterisation | 139 | < 21 | One SOM on XP |
| UGC | Galaxy redshift | 6.4 | < 21.5 | Support vector machine on XP |
| QSOC | Quasar redshift | "6" in Table 2, 4.7 in the text | < 21 | XP; DSC used for selection |

The text states 1.8 billion DSC sources, 1.26 billion UCA sources, 4.7 million QSOC redshifts and
6.4 million UGC redshifts, and says that UGC and QSOC also process 6.1 million
gravitational-lens candidates (Sect. 2.1.1, p. 3). Table 2 gives "6" for QSOC, which disagrees
with the 4.7 million of the text; the paper does not explain it. The conclusion mentions "over ten
million candidate quasar and galaxy redshifts" (Sect. 7, p. 20).

**DSC in `ap_class`** (Sect. 4.2.1, p. 8). Six classifiers give probabilities for star, galaxy
and quasar: `specmod` (example field `classprob_dsc_specmod_quasar`), `allosmod`, `combmod`,
`combmodalpha`, `specmodsupp` and `combmodsupp`. That is 18 probability fields plus a joint class
label. Our inference: the probability fields follow the pattern
`classprob_dsc_<classifier>_<star|galaxy|quasar>`; only the `specmod` quasar example is spelled
out. The paper writes the joint label as `classlabel_joint`; the official data model names it
`classlabel_dsc_joint`. `flags_dsc` gives processing information and marks outliers.

- `specmod`, `allosmod` and the third network combine XP data, astrometric and photometric
  features, or both; `combmod`, `combmodalpha` and `combmodsupp` combine the network outputs to
  favour either completeness or purity of the extragalactic classes (Sect. 4.2.1, p. 8).
  `combmod` prioritises completeness and `combmodalpha` favours purity. The paper does not say
  where `combmodsupp` sits between them.
- DR3 had three classifiers and probabilities for star, binary, white dwarf, galaxy and quasar.
  DR4 has six classifiers and only star, galaxy and quasar (Sect. 3.4, p. 5).
- Stellar contamination in the Galactic bulge and the Magellanic Clouds, and scanning-law
  artefacts, are reduced by quality cuts on the Gaia data (Sect. 4.2.1, p. 8).
- `ap_class_ir` repeats the DSC fields using non-Gaia infrared photometry. The survey is not
  named in this paper (Sect. 2.2, p. 4; Sect. 4.2.1, p. 8).
- Some class probabilities from DSC are also in `gaia_source`; the paper does not list which
  ones (Sect. 3.3, p. 5).

**UCA and OA** (Sect. 4.2.1–4.2.2, p. 8–9).

- UCA fields: `som_uca_id`, `neuron_uca_id`, `neuron_uca_dist`, `classlabel_uca`, `flags_uca`.
  When the classification is not of high enough quality, `classlabel_uca` is `OUTLIER` and no
  other UCA field is filled. Example labels: `GAL_Z01_02`, `QSO_Z25_35`, `STAR_G_LATE`,
  `STAR_M_EARLY`. Our inference: the `Z` part of galaxy and quasar labels encodes a redshift bin.
- `uca_neuron_information` has `som_id` 200202507170005 (stars), 300202507151156 (galaxies) and
  400202507151051 (quasars), neuron hit counts, `distance_fwhm` and `classlabel`.
  `uca_neuron_xp_spectra` has `xp_spectrum_prototype_flux`.
- OA fields: `neuron_oa_id`, `neuron_oa_dist`, `classlabel_oa`, `flags_oa`,
  `neuron_oa_dist_percentile_rank`, and `quality_category`. `oa_neuron_information` adds neuron
  statistics such as `bprp_colour_std_dev`, `parallax_mean`, `gal_latitude_min`;
  `oa_neuron_xp_spectra` has `xp_spectrum_prototype_flux` and `xp_spectrum_template_flux`
  (Sect. 4.2.2, p. 9; Sect. 4.4.6, p. 17).

**QSOC in `qso_candidates` and `grav_lens_redshift`** (Sect. 4.2.3, p. 9–10; Sect. 3.4, p. 7).

- `redshift_qsoc` covers $0<z<6.3891$, with `redshiftalt_qsoc` as a second, less probable
  solution, plus confidence limits, `redshift_qsoc_logprob`, `redshiftalt_qsoc_logprob`,
  `redshift_qsoc_prob`, `redshiftalt_qsoc_prob` (probability to lie inside the interval) and
  `zscore_qsoc` between 0 and 1. A low `zscore_qsoc` means at least one emission line common in
  quasar spectra is missing.
- Auxiliary fields: `ccfratio_qsoc` (relative cross-correlation value), `flags_qsoc`, and
  `gmag_qsoc`, the absolute magnitude normalised to $z=2$ in the $G$ band. Absolute magnitudes
  use a flat $\Lambda$CDM cosmology with $H_0=67.66$ km s$^{-1}$ Mpc$^{-1}$ and
  $\Omega_\Lambda=0.69034$ (Planck 2020).

**UGC in `galaxy_candidates` and `grav_lens_redshift`** (Sect. 4.2.3, p. 10).

- `redshift_ugc`, `redshift_ugc_lower`, `redshift_ugc_upper`, for 6.4 million candidates up to
  $z=0.6$. The limits are a 95% prediction interval, whereas other Apsis modules use 68%.
- UGC excludes regions of high stellar density: the Galactic plane and bulge, the Magellanic
  Clouds and M31.

**`grav_lens_redshift`** (Sect. 4.2.3, p. 11). It holds the "unfiltered and non-validated"
UGC and QSOC redshifts of gravitational-lens candidates. The source list comes from the CU4
module GravLens (Galluccio et al. 2026), which compares BP/RP spectra and photometric time series
of pairs of objects around known and candidate quasars.

## Method

- Apsis modules work on mean astrometry, mean photometry, sampled mean BP/RP (XP) spectra and mean
  RVS spectra. Some modules use outputs of others (Fig. 3, p. 3; Sect. 2.2, p. 4).
- Stellar modules mostly compare observations with synthetic spectra (MARCS, A, OB libraries, with
  PARSEC and BaSTI evolution models), while DSC, UCA, OA, UGC and ESP-ELS are trained on data or
  simulations (Sect. 2.3, p. 4; Table 2, p. 3).
- DSC methodology: Jamal et al. (2026), Jamal & Bailer-Jones (2024, 2026). UCA: Pallas-Quintela
  et al. (2024). OA: Fustes et al. (2013), Dafonte et al. (2018). QSOC: Delchambre (2018)
  (Appendix B, p. 25).
- QSOC redshift biases are traced to mismatches between observed BP/RP spectra and the simulated
  internally calibrated templates (Sect. 5.5, p. 19).
- Apsis used non-final parallax bias and passbands, stored as `parallax_bias_used_in_processing`
  and `passbands_used_in_processing`; final versions come with the main release (Sect. 2.2, p. 4).
- `gaia_source` takes the stellar $T_\mathrm{eff}$, $\log g$, $[\mathrm{M/H}]$ from the module
  chosen by a decision tree; `ap_origin` and `extinction_origin` record the table of origin
  (Sect. 3.3, p. 5; Fig. A.1, p. 25).

## Results and validation

- DSC: the paper gives no purity or completeness. It points to Jamal et al. (2026), Jamal &
  Bailer-Jones (2026) and Carballo (2026) (Appendix B, p. 25). Fig. 12 shows the number of
  sources classified by taking the class with the highest probability, without a threshold, at
  $G<20.5$, with the Magellanic Clouds excluded, $|\sin b|>0.2$ and
  `phot_bp_n_obs`, `phot_rp_n_obs` $\geq10$ (Fig. 12 caption, p. 11): `combmod` 1 425 021
  quasars and 972 969 galaxies; `combmodalpha` 1 215 830 quasars and 502 209 galaxies;
  `combmodsupp` 1 238 073 quasars and 469 429 galaxies. The paper does not say whether these
  are the full counts passing the cuts.
- QSOC against Milliquas v8 (Flesch 2023), for a random 10% of the common sources: 76.7% have
  $|\Delta z|<0.1$, and 91.3% at $G<20$. Errors come from emission-line mismatches, constant
  predictions at $z\approx0.5$ and $z\approx1$ where only one line is covered, and false
  predictions at $1\lesssim z\lesssim2$ for $G>20.7$ (Sect. 4.2.3, p. 10; Fig. 15, p. 12).
- UGC: the redshift distribution peaks at $z\approx0.18$ and fainter sources have higher
  redshifts. Above about 0.35 distinct features appear, mainly from misclassified stars or
  quasars and from high-extinction regions where redshifts are systematically overestimated
  (Sect. 4.2.3, p. 10–11; Fig. 16, p. 12). No UGC accuracy figure is given.
- Solar analogues: 12 832 candidates, shown to match the RVS spectrum of 18 Sco (Sect. 6.1, p. 19).
- Counts: classifications for 1.8 billion sources, stellar parameters from XP for one billion and
  from RVS for 36 million, 3.3 million with abundances, 1.1 million hot stars with $v\sin i$
  (Sect. 7, p. 20–21). GSP-Phot covers one billion stars against 480 million in DR3, GSP-Spec 36
  million against 6 million (Sect. 3.2, p. 5).

## Caveats and usage advice

- To remove extragalactic objects from a stellar sample, check `qso_candidates`,
  `galaxy_candidates` or the extragalactic class probabilities in `ap_class` (Sect. 5.1, p. 18).
  The stellar modules are not meant for white dwarfs, variables, binaries or extragalactic
  sources, and crowded regions are often contaminated (Sect. 5.1, p. 17–18).
- Read the flags and the quality fields of each module; missing values are possible because
  results in poorly performing parameter regions were removed in post-processing (Sect. 5, p. 17).
- Use `grav_lens_redshift` with caution (Sect. 4.2.3, p. 11).
- Apply the QSOC redshift correction file to `qso_candidates` and `grav_lens_redshift`
  (Sect. 5.5, p. 19).
- GSP-Phot gives unexpectedly high $A_G$ for some nearby stars. The paper recommends filtering
  GSP-Phot and FLAME results (also the FLAME results in `ap_rvs`) with `logposterior_gspphot`
  "around -15000 or, to be more conservative, -10000" (Sect. 5.2, p. 18). Our inference of the
  form:

```sql
WHERE logposterior_gspphot > -15000
```

- Some high-extinction regions in the second quadrant show metallicities correlated with the
  extinction. Below 3000 K the RVS spectra carry little information on $[\mathrm{M/H}]$ and
  $\log g$ (Sect. 5.2, p. 18).
- Known catalogue issues (Sect. 5.3, p. 18): the time stamps in `ap_xp_epoch` and `ap_rvs_epoch`
  are onboard mission time in nanoseconds rather than TCB days since 2010; `ew_halpha` and
  `ew_halpha_uncertainty` in `ap_xp_epoch` (data-model names `ew_espucd_halpha` and `ew_espucd_halpha_uncertainty`) are zero; calibrated GSP-Spec abundances remain in
  `ap_rvs` and `ap_chem` when the raw value was removed, so require that the raw value exists;
  some sources are missing from `ap_emission`, and a complementary dataset is published. The
  known-issues page is https://www.cosmos.esa.int/web/gaia/dr4#knownissues.
- Quality selections quoted in the paper: `flags_flame LIKE '0___'` (input data quality only,
  Sect. 4.4.1, p. 13); `flags_esphs` equal to 0 or 1 (Sect. 4.4.3, p. 15); GSP-Spec flags zero
  in the first eight characters for the high-quality sample (Fig. 20 caption, p. 15).
- Solar-analogue selection (Sect. 6.1, p. 19), together with the high-quality sample of Palicio
  et al. (2026):

```sql
phot_g_mean_mag < 16
AND parallax / parallax_error > 20
AND ABS(teff_gspspec_calib - 5772) < 100
AND ABS(logg_gspspec_calib - 4.44) < 0.25
AND ABS(mh_gspspec_calib - 0.0) < 0.2
AND ABS(mass_flame_spec - 1.0) < 0.05
AND ABS(radius_flame_spec - 1.0) < 0.2
```

- Tools and datasets: extinction as a function of $(l,b)$, a do-it-yourself optimum extinction
  map, `dustapprox`, bolometric corrections, a T Tauri probability estimator, the GUASOM-DR4 map
  viewer, GaiaGravLensXPy, the QSOC redshift correction, and notebooks (Sect. 5.4–5.6, p. 18–20).

## Extragalactic relevance

- DSC, UCA and OA give independent XP-based star, galaxy and quasar opinions for 1.8 billion
  sources; UGC and QSOC give redshifts for galaxy and quasar candidates; `grav_lens_redshift`
  covers lens candidates (Sect. 2.1.1, p. 3; Sect. 4.2, p. 8–11).
- Galaxies are extended and their XP spectra are smeared to a rounder shape (Fig. 1 caption,
  p. 2).
- GSP-Phot was also run with specific priors for LMC, SMC, M31 and M33 sources; the results are in
  `gaiadr4.m31_m33_members` and `gaiadr4.lmc_smc_members` of the performance-verification paper
  (Sect. 4.4.1, p. 13). UGC excludes the Magellanic Cloud and M31 regions (Sect. 4.2.3, p. 10).
- Globular clusters and compact stellar systems are not discussed. Our inference: the stellar
  modules assume single stars and are not designed for unresolved clusters, and `ESP-UCD` means
  ultra-cool dwarfs, not ultra-compact dwarf galaxies.
- Our inference: the DSC and UCA labels are a practical way to reject background galaxies and
  quasars from lists of compact stellar systems.

## Where to look in the paper

- Table 2 (p. 3): module summary; Table 3 (p. 6): the 23 tables; Table 4 (p. 10): parameter names.
- Fig. 1 (p. 2): XP spectra of stars, quasars and galaxies; Fig. 12 (p. 11): DSC colour–colour
  maps with counts; Fig. 13 (p. 12): UCA galaxy SOM; Fig. 14 (p. 12): OA SOM.
- Fig. 15 (p. 12): QSOC against Milliquas; Fig. 16 (p. 12): `redshift_ugc` against $G$.
- Fig. A.1 (p. 25): decision tree for `gaia_source` parameters.

## Errata and open questions

- QSOC row count: 6 million (Table 2, p. 3) against 4.7 million (Sect. 2.1.1, p. 3).
- The IR data behind `ap_class_ir` are not named, and the `gaia_source` DSC columns are not listed.
- No DSC purity, completeness or recommended probability threshold in this paper; see Jamal et al.
  (2026), A&A 711, A62.
- The section numbers of the online documentation in Table 1 (p. 2) did not extract cleanly;
  check them on the documentation site.
