# Data products

Which tables does Gaia DR4 publish, how large are they, and which are new? This page is the
catalogue of the archive tables, generated from the official
[DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4) (read 2026-12-02). Use it to find
the table that holds a quantity, and to judge whether a query or a download is feasible.

## In short

- The archive has 117 main tables in 18 sections, 22 performance-verification tables and 5
  supplementary non-single-star tables. The list, with descriptions, is recorded in
  `records/dr4_archive_tables.csv` and `records/dr4_supplementary_tables.csv`, written by
  `scripts/fetch_dr4_table_list.py`.
- `gaia_source` (2,000,033,276 rows, 586 GB) is no longer the whole catalogue: it is a
  consolidated selection of sources with high-quality astrometry and photometry, whose
  parameters may come from different pipelines. The `all_source_*` tables (2,793,009,568 rows
  each) cover nearly all sources.
- Epoch data are published for the first time for all sources: astrometry (62 TB), images
  (113 TB), photometry (7.2 TB per field-of-view transit, 23 TB per CCD), BP/RP spectra (119 TB)
  and RVS spectra (49 TB). They are reached through DataLink, not TAP.
- Most DR3 objects keep their `source_id`, but merges, splits and deletions changed others;
  `dr3_neighbourhood` (2,448,832,159 rows) links the two releases ([data access](data_access.md)).
- Every column of the 136 tables described in the DR4 data model (5,548 columns, with short
  description, type and unit) is recorded in `records/dr4_datamodel_columns.csv`, written by
  `scripts/fetch_dr4_datamodel_columns.py`. The column names quoted on these pages were checked
  against it.
- The total volume is about 400 TB, against 10 TB for DR3
  ([DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4)).

## How the main catalogue is organized

DR4 separates the processing outputs from the consolidated catalogue:

| Layer | Tables | What it holds |
| --- | --- | --- |
| Consolidated | `gaia_source` | One row per high-quality source, with the best astrometry, photometry, radial velocity and astrophysical parameters chosen among the pipelines; `astrometry_origin`, `g_photometry_origin`, `colour_origin` and `ap_origin` name the table each value comes from |
| All sources | `all_source_astrometry`, `all_source_photometry`, `all_source_rvs`, `all_source_flags` | The core-pipeline results for nearly all sources, including those not in `gaia_source`, with quality and spurious-source flags |
| Specialized pipelines | `gaia_source_environment` (SEAPipe), `crowded_field_source`, `nss_*`, `vari_*`, `ap_*`, `galaxy_candidates`, `qso_candidates` | Results of each pipeline; some replace the core values in `gaia_source` |
| Epoch and image data | `epoch_*`, `xp_epoch_spectrum`, `rvs_epoch_*`, `onboard_detection_*` | Per-transit data, through DataLink or TAP |
| Cross-matches | `dr3_neighbourhood`, `all_source_match`, `crowded_field_source_environment_match`, `gaia_crf4_external_names` | Links between DR4 source lists, DR3 and external quasar catalogues |

Sources: the table descriptions on the [DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4)
and the `gaia_source` data model
(<https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html>).

:::{warning}
A query on `gaia_source` alone misses sources that are only in `all_source_*`, and for about
3 million non-single stars `gaia_source` has no parallax or proper motion although the NSS
tables do ([known issues](known_issues.md)). Check the `*_origin` columns before mixing
quantities from different tables.
:::

## The tables

"Rows" and "Volume" are copied from the DR4 content page. "New" marks tables that the page
labels new in DR4 or new in the archive. Access is by TAP (ADQL queries) or DataLink (per-source
products); see [data access](data_access.md).

### Gaia Data Release 4

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `gaia_source` | 2,000,033,276 | 586 GB | TAP |  | Sources considered to have both high-quality astrometry and high-quality photometry. In contrast to previous data releases, the parameters in this table are … |
| `spurious_signal` | 1,984,198,752 | 182 GB | TAP | new in archive | This table contains a variety of statistics and models which can help in the identification of scan-angle related (spurious) signals. |

### All-source

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `all_source_astrometry` | 2,793,009,568 | 610 GB | TAP | yes | Astrometric parameters obtained for nearly all sources. The sole exceptions are the sources only recognized in the special crowded-fields processing (see the … |
| `all_source_flags` | 2,793,009,568 | 44 GB | TAP | yes | Compiles a selection of flags of interest for each source published in the Gaia catalogue. |
| `all_source_match` | 219,570,989 | 3.0 GB | TAP | yes | Global cross-match table compiling all source_id associations between those in all_source_astrometry, gaia_source_environment, and crowded_field_source. |
| `all_source_photometry` | 2,793,009,568 | 755 GB | TAP | yes | Photometric parameters in the G and, where applicable, BP and/or RP band obtained for nearly all sources except those in crowded_field_source and … |
| `all_source_rvs` | 312,247,580 | 28 GB | TAP | yes | Parameters such as radial velocities, spectral line broadening, and Grvs magnitudes, derived from the Radial Velocity Spectrometer (RVS). |
| `crowded_field_source_environment_match` | 2,297,322 | 27 MB | TAP | yes | A cross-match table between the individual source lists coming from the Crowded Field and Source Environment analysis pipelines. |

### Astrometry

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `epoch_astrometry` | 129,625,750,708 | 62 TB | DataLink | yes | Time series of astrometric data, i.e. individual astrometric measurements for all sources treated in the main astrometric processing. |
| `epoch_image` | 129,754,155,338 | 113 TB | DataLink | yes | Image data from the Gaia CCDs for all sources treated in the main astrometric processing. These are pre-processed and sky-projected individual CCD sample … |

### Astrophysical parameters

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `ap_chem` | 35,825,564 | 1.6 GB | TAP |  | Abundances of chemical elements of stars derived from mean RVS spectra by the General Stellar Parametrizer - Spectrometry (GSP-Spec) module. |
| `ap_class` | 1,791,382,242 | 105 GB | TAP |  | Classification probabilities and astrophysical parameters of sources derived by Discrete Source Classification (DSC), Outlier Analysis (OA), and Unsupervised … |
| `ap_class_ir` | 533,490,385 | 30 GB | TAP | yes | Classification probabilities and parameters of sources derived by Discrete Source Classification (DSC) using Gaia data and external infrared photometry. |
| `ap_emission` | 42,249,078 | 4.5 GB | TAP |  | Astrophysical properties of emission-line or active stars derived with the Extended Stellar Parametrizer Cool Stars (ESP-CS) and the Extended Stellar … |
| `ap_hot` | 13,045,699 | 1.1 GB | TAP |  | Astrophysical parameters of hot stars derived with Extended Stellar Parametrizer - Hot star (ESP-HS) module. |
| `ap_rvs` | 35,825,564 | 9.8 GB | TAP |  | Astrophysical parameters of stars derived from mean Radial Velocity Spectrometer (RVS) spectra with General Stellar Parametrizer - Spectrometry (GSP-Spec) and … |
| `ap_rvs_epoch` | 363,457 | 165 MB | TAP | yes | Astrophysical parameters, and in some cases the abundances, derived from the epoch Radial Velocity Spectrometer (RVS) spectra for RRLyrae and Cepheids with the … |
| `ap_xp` | 999,939,280 | 298 GB | TAP |  | Astrophysical parameters from mean BP/RP spectra derived with the Extended Stellar Parametrizer Ultra Cool Dwarfs (ESP-UCD), Extended Stellar Parametrizer … |
| `ap_xp_epoch` | 355,690 | 28 MB | TAP | yes | Astrophysical parameters derived from the epoch RP spectra with Extended Stellar Parametrizer Ultra Cool Dwarfs (ESP-UCD) module. |
| `ap_xp_supp` | 998,978,501 | 643 GB | TAP |  | Astrophysical parameters from mean BP/RP spectra derived with Generalised Stellar Parametrizer PHOTometry (GSP-Phot). Each source has been analysed with three … |
| `interstellar_medium_params` | 1,272,138 | 167 MB | TAP |  | Diffuse Interstellar Band (DIB) parameters derived from stacked spectra with DIB-Spec module; binned in galactic latitude, longitude, and distance. |
| `interstellar_medium_spectra` | 408,356,298 | 2.9 GB | TAP |  | Stacked Interstellar Medium Spectra as derived with DIB-Spec module; binned in galactic latitude, longitude, and distance. |
| `mcmc_samples_gsp_phot` | 998,981,564 | 9.3 TB | DataLink |  | Parameter distributions from Markov Chain Monte Carlo (MCMC) chain of the Generalised Stellar Parametrizer PHOTometry (GSP-Phot) module. |
| `oa_neuron_information` | 900 | 258 kB | TAP |  | Each entry corresponds to parameters estimated for one particular neuron of the Self-Organised Map using the Outlier Analysis (OA) module. |
| `oa_neuron_xp_spectra` | 78,300 | 449 kB | TAP |  | Prototype BP/RP spectrum for a particular neuron given in the oa_neuron_information table. |
| `total_galactic_extinction_map` | 67,092,480 | 306 MB | TAP |  | Total Galactic Extinction (TGE) map for the monochromatic extinction at 542.9 nm. |
| `total_galactic_extinction_map_opt` | 3,145,728 | 25 MB | TAP |  | This table provides an optimum version of the Total Galactic Extinction map for the monochromatic extinction at 542.9 nm, at a single HEALPix level 9. |
| `training_sources_dsc` | 1,173,307 | 7.9 MB | TAP | yes | Sources used in training the Apsis/DSC (Discrete Source Classifier) module. |
| `training_sources_uca_oa` | 8,753,009 | 58 MB | TAP | yes | Reference sources used by the UCA and OA modules as part of the Apsis processing chain. |
| `uca_neuron_information` | 581 | 76 kB | TAP | yes | Each entry corresponds to parameters estimated for one particular neuron of the Self-Organised Map using the UCA module. |
| `uca_neuron_xp_spectra` | 50,547 | 202 kB | TAP | yes | Prototype BP/RP spectrum for a particular neuron given in the uca_neuron_information table. |

### Auxiliary

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `bam_observation` | 14,611,182 | 2.3 TB | TAP | yes | Data from the Basic-Angle Monitor (BAM), i.e. from the on-board metrology interferometer designed to continually measure the variations of the effective angle … |
| `commanded_scan_law` | 17,327,341 | 985 MB | TAP |  | Representation of the Gaia scanning law over the 66 month time period covered by the Gaia Data Release 4 including the Ecliptic Pole Scanning at the beginning … |
| `gaia_gap` | 30,162 | 346 kB | TAP | new in archive | This table lists all time intervals excluded from the astrometric, photometric and/or spectroscopic data processing of the Gaia observations. Gaps are time … |
| `gbot_observation` | 6,226 | 219 kB | TAP | yes | Ground-based position measurements of the Gaia satellite taken by the Ground-Based Optical Tracking (GBOT) project for the purpose of Gaia orbit reconstruction. |
| `onboard_detection_af_xp` | 154,760,472,468 | 1.9 TB | TAP | yes | Object logs for the astrometric field and the BP and RP fields, corresponding to on-board detections in the sky mapper. This table contains low-precision … |
| `onboard_detection_rvs` | 10,069,932,438 | 141 GB | TAP | yes | Object logs for the radial velocity spectrometer (RVS) field, corresponding to on-board detections in the sky mapper. This table contains low-precision … |

### Bright stars

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `bright_source_astrometry` | 49 | 55 kB | TAP | yes | Astrometric parameters of 49 of the 51 brightest stellar sources in the sky, obtained using a special observation mode and special data processing methods. |
| `bright_source_epoch_astrometry` | 663 | 410 kB | DataLink | yes | Time series of astrometric data, i.e. the individual astrometric measurements for the same 49 among the 51 brightest stars for which the astrometric parameters … |

### Cross match

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `dr3_neighbourhood` | 2,448,832,159 | 29 GB | TAP | yes | Users wishing to look up the DR4 record for an astrophysical source identified in E/DR3 must not simply extract the record from DR4 having the same source … |

### Crowded fields

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `crowded_field_coverage_map` | 67,851 | 357 kB | TAP | yes | Coverage maps of Crowded Fields. For each HEALPix cell covering the crowded field region the number of scans is given. |
| `crowded_field_epoch_astrometry` | 662,551,394 | 46 GB | DataLink | yes | Time series of astrometric data, i.e. the individual astrometric measurements for the sources treated in the special crowded-field processing. |
| `crowded_field_epoch_photometry` | 662,551,394 | 15 GB | DataLink | yes | Time series of photometric data, i.e. the individual photometric measurements for the sources treated in the special crowded-field processing. |
| `crowded_field_image` | 12,314 | 584 GB | DataLink | yes | Electronically de-biased and astrometrically calibrated images of crowded-fields published as FITS files. |
| `crowded_field_image_summary` | 12,314 | 3.0 MB | TAP | yes | Metadata for electronically de-biased and astrometrically calibrated crowded field images published as FITS files. |
| `crowded_field_source` | 19,719,087 | 5.0 GB | TAP |  | Sources created with the crowded-field image analysis pipeline. |

### Extra-galactic

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `galaxy_candidates` | 8,120,093 | 1.1 GB | TAP |  | Parameters derived from various modules dedicated to the classification and characterisation of sources considered as galaxy candidates. |
| `galaxy_morphology_input_list` | 6,622,629 | 58 MB | TAP |  | List of input catalogues used to select any given source for which morphological analysis parameters are provided in the galaxy_candidates table. |
| `grav_lens_combination` | 4,016,822 | 144 MB | TAP |  | Information relevant at the level of a gravitational lens multiplet system analysed around lensed sources. |
| `grav_lens_component` | 7,286,992 | 721 MB | TAP |  | Potential gravitational lens components (including the quasars). |
| `grav_lens_input_list` | 4,583,376 | 56 MB | TAP |  | List of input catalogues used to select any given source analysed by the Gravitational Lens module. |
| `grav_lens_observation` | 329,166,843 | 20 GB | TAP |  | Observations used for gravitational lens search. |
| `grav_lens_outlier` | 35,712,643 | 2.1 GB | TAP |  | Individual observations that have been discarded as outliers from the analysis of the gravitational lenses. |
| `grav_lens_redshift` | 6,109,832 | 551 MB | TAP | yes | Quasar and galaxy redshifts associated with an input list of quasars and lens components given in the corresponding gravitational lens component table. |
| `grav_lens_xp_mean_spectrum` | 3,016,406 | 50 GB | DataLink | yes | Internally-calibrated mean BP/RP spectra of a given gravitational lens component in continuous representation. |
| `qso_candidates` | 5,370,820 | 614 MB | TAP |  | Parameters derived from various modules dedicated to the classification and characterisation of sources considered as QSO candidates. |
| `qso_morphology_input_list` | 4,580,317 | 53 MB | TAP |  | List of input catalogues used to select those sources for which morphological analysis was performed in the QSO candidates table. |

### Non-single stars

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `nss_acceleration_astro` | 3,365,947 | 1.2 GB | TAP |  | Non-single-star (NSS) astrometric solution models for sources having a non-linear proper motion which is compatible with an acceleration solution. |
| `nss_epoch_flags` | 2,677,248,510 | 20 GB | DataLink | yes | Flags indicative of whether certain observations were used or not for the non-single stars processing. It can be used in combination with the epoch tables … |
| `nss_masses` | 4,323,300 | 171 MB | TAP | new in archive | Masses derived from the non-single stars (NSS) solutions with orbital parameters. |
| `nss_multiple_orbits` | 16,681 | 128 MB | TAP | yes | Non-single-star orbital models for sources compatible with solutions having more than two bodies. |
| `nss_multiplicity` | 229,083,823 | 2.3 GB | TAP | yes | Source may be involved in more than one resolved pair. This table list all pairs involving a given source. |
| `nss_non_linear_spectro` | 79,653 | 66 MB | TAP |  | Non-single-star orbital models for spectroscopic binaries compatible with a trend. |
| `nss_resolved_pair` | 22,829,105 | 8.4 GB | TAP | yes | Non-single-star astrometric models for resolved pairs of sources being physically bound (in contrast with chance alignment pairs). |
| `nss_two_body_orbit` | 5,901,111 | 2.7 GB | TAP |  | Non-single-star orbital solution parameters for sources compatible with an orbital two-body solution. This covers astrometric binaries, spectroscopic binaries, … |
| `nss_vim_fl` | 3,775 | 38 MB | TAP |  | Non-single-star solution parameters for sources compatible with a Variability-Induced Mover (VIM) solution. |
| `optical_pair` | 10,487,303 | 207 MB | TAP | yes | Optical Pairs / chance alignment of spatially close sources. |

### Photometry

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `epoch_photometry` | 121,845,163,512 | 7.2 TB | DataLink | yes | Time series of photometric data aggregated per FOV-transit, i.e. the light curve at FoV level for a given source in the G, BP and RP bands. |
| `epoch_photometry_ccd` | 121,845,163,512 | 23 TB | DataLink | yes | Time series of photometric data at CCD-transit level, i.e. the light curve at FoV level for a given source in the G band. |
| `synthetic_photometry_gspc` | 566,546,415 | 58 GB | TAP |  | Synthetic photometry generated from the Gaia BP/RP mean spectra and standardised using wide and reliable sets of external standard stars. Provided in a … |

### Reference frame

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `frame_rotator_source` | 1,883,052 | 12 MB | TAP |  | Sources used to compute the Gaia reference frame. |
| `gaia_crf4` | 4,196,349 | 54 MB | TAP | yes | Gaia Celestial Reference Frame (Gaia-CRF4) table. |
| `gaia_crf4_external_names` | 25,920,818 | 155 MB | TAP |  | Full cross-match information for the Gaia Celestial Reference Frame (Gaia-CRF4) sources. The Gaia-CRF4 sources were selected from the cross-matches with … |

### Science alerts

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `alerts_mixedin_sourceids` | 150 | 16 kB | TAP |  | List of identifiers for mixed-in sources for Gaia Photometric Science Alerts, where transits from the primary source are mixed with other sources in the … |
| `science_alerts` | 10,856 | 224 kB | TAP |  | Gaia Photometric Science Alerts triggered in the time span covered by DR4, i.e. 25-07-2014 to 20-01-2020. |
| `sso_alerts` | 22,476 | 207 kB | TAP |  | Transit IDs of observations that have have been associated with published asteroid alerts. |

### Simulation

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `gaia_source_simulation` | 1,483,578,556 | 152 GB | TAP |  | Gaia Simulations - Sources realised according to the Gaia Object Generator (GOG) simulation. Observed attributes are given with simulated observational … |
| `gum_galaxy` | 112,938,851 | 9.7 GB | TAP | yes | Gaia Simulations (GUM Galaxies). Table of simulated unresolved galaxies according to the Gaia Universe Model Simulation (GUMS). |
| `gum_mw` | 3,946,617,210 | 363 GB | TAP |  | Gaia Simulations (GUM Milky Way). Table of simulated galactic stars according to the Gaia Universe Model Simulation (GUMS). |
| `gum_qso` | 1,641,164 | 138 MB | TAP | yes | Gaia Simulations (GUM QSO). Table of simulated QSOs according to the Gaia Universe Model Simulation (GUMS). |
| `gum_sn` | 4,862 | 34 MB | TAP | yes | Gaia Simulations (GUM Supernovae). Table of simulated supernovae according to the Gaia Universe Model Simulation (GUMS). |

### Solar system

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `sso_observation` | 60,542,356 | 13 GB | TAP |  | Solar System objects (SSO) - observations. Each table row contains data obtained during the transit of the source on a single CCD, during a single transit. The … |
| `sso_reflectance_spectrum` | 436,551 | 13 MB | TAP |  | Solar system objects (SSO) - Mean BP/RP reflectance spectra of asteroids computed as the ratio between the asteroid flux and an averaged solar analogue flux. |
| `sso_source` | 436,551 | 145 MB | TAP |  | Solar system objects (SSO) - sources. Data related to Solar System objects observed by Gaia. Quantities are related to single objects. |
| `sso_xp_epoch_spectrum` | 8,656,146 | 6.9 GB | DataLink | yes | Solar system objects (SSO) - Epoch BP and RP spectra collected at transit level for SSO sources. |

### Source environment

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `gaia_source_environment` | 217,242,690 | 26 GB | TAP | yes | Astrometry, photometry, and related information for sources detected by the SEAPipe processing in the surrounding of sources in the main Gaia source catalogue. |
| `residual_image` | 7,036,695 | 346 GB | DataLink | yes | Reconstructed 2-dimensional image centred on the source given by the source identifier. The 2D image is reconstructed from the window data from multiple … |

### Spectroscopy

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `rvs_epoch_parameters_double` | 787,312 | 128 MB | DataLink | yes | FOV-transit-level information for the radial velocity, spectral line broadening, and Grvs magnitudes for double-lined transits. |
| `rvs_epoch_parameters_single` | 6,910,423,894 | 323 GB | DataLink | yes | FOV-transit-level information for radial velocity, spectral line broadening, and Grvs magnitudes for single-lined transits. |
| `rvs_epoch_spectrum` | 6,910,785,949 | 49 TB | DataLink | yes | RVS spectra combined at the FOV-transit level. The spectra are in the solar barycentric frame and normalized. |
| `rvs_mean_spectrum` | 250,022,127 | 1.8 TB | DataLink |  | RVS mean sampled spectra. The spectra are in the rest frame and are normalised. |
| `rvs_transit_description` | 9,020,054,046 | 175 GB | TAP | yes | CCD level information for RVS transits. |
| `rvs_two_body_orbit` | 638,966 | 99 MB | TAP | yes | Spectroscopic binary solutions derived from the analysis performed by the Line Integral Analysis (LIA) modules, using both the astrometric orbital solutions … |
| `xp_continuous_mean_spectrum` | 1,824,229,813 | 22 TB | DataLink |  | Mean BP and RP spectra based on the continuous representation in basis functions. |
| `xp_epoch_crowding` | 62,849,341,218 | 1.1 TB | DataLink | yes | Information on both treated and untreated crowding for both BP and RP CCDs for a FoV transit. |
| `xp_epoch_spectrum` | 121,070,897,406 | 119 TB | DataLink | yes | Epoch BP and RP spectra collected at transit level (with the exception of Solar System Objects (SSO) sources). |
| `xp_summary` | 1,824,229,813 | 55 GB | TAP | yes | Auxiliary information about the mean BP/RP spectrum of a given source. |

### Variability

| Table | Rows | Volume | Access | New | Description |
| --- | --- | --- | --- | --- | --- |
| `vari_agn` | 1,966,371 | 196 MB | TAP |  | Active galactic nuclei. |
| `vari_cepheid` | 19,339 | 128 MB | TAP |  | Cepheids. |
| `vari_classifier_feature` | 277,756,221 | 39 GB | TAP | yes | Environment and period-search derived features used by the supervised variability classifiers. |
| `vari_classifier_result` | 315,099,329 | 35 GB | TAP |  | Variability classification results of all classifiers. |
| `vari_compact_companion` | 6,224 | 33 MB | TAP |  | Compact companion candidates. |
| `vari_eclipsing_binary` | 2,392,500 | 419 MB | TAP |  | Eclipsing binaries resulting from variability analysis. |
| `vari_epoch_flags` | 22,216,717,970 | 158 GB | DataLink | yes | Flags indicative of whether certain observations were used or not for the variable stars processing VariPipe. It can be used in combination with the epoch … |
| `vari_flaring_star` | 89,355 | 110 MB | TAP | yes | Flaring star. |
| `vari_gvd_classifier_feature` | 403,061,676 | 28 GB | TAP | yes | Features used by the General Variability Detection (GVD) classifiers. |
| `vari_long_period_variable` | 4,437,454 | 459 MB | TAP |  | Long Period Variable stars. |
| `vari_microlensing` | 1,360 | 28 MB | TAP |  | Microlensing events. |
| `vari_planetary_transit` | 1,007 | 8.6 MB | TAP |  | Planetary transit candidate events. |
| `vari_pms_oscillator` | 323 | 1.9 MB | TAP | yes | Pre-main-sequence oscillators. |
| `vari_rad_vel_statistics` | 15,249,549 | 1.2 GB | TAP | yes | Statistical parameters of radial velocity time series. |
| `vari_rotation_modulation` | 18,237,848 | 29 GB | TAP |  | Solar-like stars with rotational modulation. |
| `vari_rrlyrae` | 246,380 | 205 MB | TAP |  | RR Lyrae stars. |
| `vari_short_timescale` | 8,386,659 | 242 MB | TAP |  | Short-timescale variables. |
| `vari_summary` | 403,061,676 | 137 GB | TAP |  | Information on where a source can be found in the different Variability tables and statistical parameters of timeseries, using only transits not rejected. |
| `vari_unsupervised` | 101,836,005 | 16 GB | TAP | yes | Various features computed from the unsupervised classification and clustering from the variability analysis. |
| `vari_yso` | 218,341 | 35 MB | TAP | yes | Young stellar objects. |

### Performance verification and supplementary tables

| Table | Paper or content | Note |
| --- | --- | --- |
| `lmc_smc_members` | Gaia Data Release 4: From the Magellanic Clouds to M31 and M33 |  |
| `m31_m33_members` | Gaia Data Release 4: From the Magellanic Clouds to M31 and M33 |  |
| `gbms` | Gaia Data Release 4: The bottom of the main sequence |  |
| `gbms_multiples` | Gaia Data Release 4: The bottom of the main sequence |  |
| `gbms_selection_function` | Gaia Data Release 4: The bottom of the main sequence |  |
| `cluster_members` | Gaia Data Release 4: Star Clusters: Detection, dynamics, and stellar variability | Expected in 2027 |
| `cluster_means` | Gaia Data Release 4: Star Clusters: Detection, dynamics, and stellar variability | Expected in 2027 |
| `epoch_photometry_time_delays` | Gaia Data Release 4: Time delays in lensed quasars | Expected in 2027 |
| `bh_two_body_orbit` | Gaia Data Release 4: Dormant black holes discovered in binaries |  |
| `nearest_stars_dynamics` | Gaia Data Release 4: High accuracy dynamics of the nearest stars |  |
| `resolved_pair_orbit` | Gaia Data Release 4: The mass-luminosity relation |  |
| `nss_orbital_alternative_validation_criteria_k1_a0` | Gaia Data Release 4: Exploring the Brown Dwarf Desert and the Architectures of Multiple Systems from Stellar Companions down to Giant Planets |  |
| `nss_orbital_alternative_validation_criteria_k1_a23` | Gaia Data Release 4: Exploring the Brown Dwarf Desert and the Architectures of Multiple Systems from Stellar Companions down to Giant Planets |  |
| `nss_orbital_alternative_validation_criteria_k2_a0` | Gaia Data Release 4: Exploring the Brown Dwarf Desert and the Architectures of Multiple Systems from Stellar Companions down to Giant Planets |  |
| `astrometric_satellite_detections` | Gaia Data Release 4: Dynamical and physical properties of small bodies from epoch astrometry |  |
| `astrometric_satellite_phys_model` | Gaia Data Release 4: Dynamical and physical properties of small bodies from epoch astrometry |  |
| `onboard_sso_af_detection` | Gaia Data Release 4: Dynamical and physical properties of small bodies from epoch astrometry |  |
| `asteroid_family_proper_elements` | Gaia Data Release 4: Asteroid families as seen by Gaia |  |
| `gaia_exoplanet_candidates` | Gaia Data Release 4: The Exoplanet Candidate Catalogue |  |
| `rv_combined_orbital_solutions` | Gaia Data Release 4: The Exoplanet Candidate Catalogue |  |
| `rv_constrained_multiple_systems` | Gaia Data Release 4: The Exoplanet Candidate Catalogue |  |
| `rv_constrained_single_systems` | Gaia Data Release 4: The Exoplanet Candidate Catalogue |  |
| `nss_acceleration_astro_supp` | Bright source solutions of astrometric NSS pipelines | Same datamodel as original table. |
| `nss_masses_supp` | Bright source solutions of astrometric NSS pipelines | Same datamodel as original table. |
| `nss_multiple_orbits_supp` | Bright source solutions of astrometric NSS pipelines | Same datamodel as original table. |
| `nss_resolved_pair_supp` | Bright source solutions of astrometric NSS pipelines | Same datamodel as original table. |
| `nss_two_body_orbit_supp` | Bright source solutions of astrometric NSS pipelines | Same datamodel as original table. |

## Sources

- DR4 content page: <https://www.cosmos.esa.int/web/gaia/dr4> (read 2026-12-02), recorded in
  `records/dr4_archive_tables.csv` and `records/dr4_supplementary_tables.csv`.
- DR4 data model, Chapter 25 of the documentation:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/>.
