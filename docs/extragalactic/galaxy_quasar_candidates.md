# Galaxy and quasar candidates

Gaia DR4 publishes two integrated extragalactic tables, `qso_candidates` and
`galaxy_candidates`, plus the defining table of the Gaia Celestial Reference Frame 4
(`gaia_crf4`) and the tables of a gravitational-lens search. This page explains how the two
candidate tables were assembled, what each column group comes from, how pure they are, and how
to draw a cleaner sample. It is written for users who want galaxies, quasars or AGN from Gaia,
and for users who want to remove them from a stellar or compact-object sample.

## In short

- `qso_candidates` has 5,370,820 rows and `galaxy_candidates` 8,120,093
  ([DR4 content](https://www.cosmos.esa.int/web/gaia/dr4)). Both are "complete rather than pure":
  they are unions of sources selected by several DPAC modules, and "a significant fraction of
  sources in the tables are of stellar nature"
  ([Sect. 17.5.1](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_exploitation/ssec_cu3qso_exploitation_qso.html)).
- Each row carries the outputs of every module that analysed the source: classifications (DSC,
  Vari-Classification, OA, UCA), redshifts (QSOC for quasars, UGC for galaxies), surface
  brightness profiles and variability statistics. Parameters are often given for sources that a
  module did not select
  ([Sect. 17.2.3](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_qso/ssec_cu3qso_qso_account.html),
  [Sect. 17.3.3](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_gal/ssec_cu3qso_gal_account.html)).
- The documentation gives two queries for purer samples: 2,919,816 quasar candidates (54% of the
  table, against 29% in DR3) and 6,967,282 galaxy candidates (86%, against 60% in DR3)
  ([Sect. 17.5](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_exploitation/)).
- Gaia-CRF4 counts 2,827,696 quasars, almost all of the purity-oriented candidates; the purer
  quasar query adds only 92,106 sources to it
  ([Sect. 17.5.1](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_exploitation/ssec_cu3qso_exploitation_qso.html)).
- 475,489 sources are in both tables. They are mostly galaxies, some with an active nucleus, and
  347,704 of them are Gaia-CRF4 sources: the frame has a "galaxy and extended source component"
  ([Sect. 17.4.7](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_char/ssec_cu3qso_common.html)).
- Quasar redshifts (`redshift_qsoc`) agree with Milliquas to $|\Delta z|<0.1$ for 76.7% of the
  common sources (91.3% at $G<20$); galaxy redshifts (`redshift_ugc`) reach $z=0.6$ and need
  caution above about 0.35
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.3, p. 10–11).
- Quasars and galaxies selected by structure-sensitive statistics have corrected parallaxes
  that are too negative, typically by 100 µas or more
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)); see
  [extended and compact sources](extended_sources.md).

## How the tables were built

Each table is the union of the sources that each contributing module considered eligible. The
selection rules are those of Tables 17.1 and 17.4 of the documentation
([Sect. 17.2.2](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_qso/ssec_cu3qso_qso_sources.html),
[Sect. 17.3.2](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_gal/ssec_cu3qso_gal_sources.html)).
"Selected" counts the eligible sources; "featured" counts the rows that carry the module's
parameters (Tables 17.2 and 17.5).

### `qso_candidates`

| Module | Selection rule | Selected | Featured |
| --- | --- | --- | --- |
| Gaia-CRF4 | All sources from `gaia_crf4` | 2 827 696 | 2 827 696 |
| Surface brightness | `host_galaxy_flag` ≠ 4 | 350 108 | 2 907 152 |
| Vari-Classification | `vari_best_class_name` = 'AGN' | 2 243 133 | 2 561 954 |
| DSC | 'quasar' probability of any of the six DSC classifiers > 0.5 | 4 043 245 | 5 348 158 |
| QSOC | `zscore_qsoc` > 0.5 & `redshift_qsoc_logprob` > 3 | 2 346 841 | 4 728 420 |
| Vari-AGN | All sources from `vari_agn` | 1 966 371 | 1 966 371 |
| OA | Not a selecting module | N/A | 3 803 643 |
| UCA | Not a selecting module | N/A | 4 297 449 |

The overlaps (Table 17.3) show that Gaia-CRF4 contains most of the surface brightness,
Vari-Classification and Vari-AGN samples (334,384, 2,169,576 and 1,925,814 sources), but only
2,192,344 of the 4,043,245 DSC and 1,605,014 of the 2,346,841 QSOC sources. The documentation
reads this as a sign that DSC and QSOC "are more prone to stellar contamination"
([Sect. 17.2.3](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_qso/ssec_cu3qso_qso_account.html)).

### `galaxy_candidates`

| Module | Selection rule | Selected | Featured |
| --- | --- | --- | --- |
| Surface brightness | All sources produced by the module | 3 412 904 | 3 412 904 |
| Vari-Classification | `vari_best_class_name` = 'GALAXY' | 2 970 618 | 3 079 525 |
| DSC | 'galaxy' probability of any of the six DSC classifiers > 0.5 | 2 780 453 | 8 119 959 |
| UGC | All sources accepted by UGC (an unpublished internal flag) | 6 388 643 | 6 388 643 |
| OA | Not a selecting module | N/A | 4 987 086 |
| UCA | Not a selecting module | N/A | 7 475 544 |

The surface brightness and UGC samples overlap strongly (2,870,654 sources), as do UGC and
Vari-Classification (2,837,977); DSC overlaps least (Table 17.6,
[Sect. 17.3.3](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_gal/ssec_cu3qso_gal_account.html)).
UGC excludes the Galactic plane and bulge, the Magellanic Clouds and M31
([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.3, p. 10).

:::{note}
Our inference: the "featured" counts explain why queries on morphology columns return more
rows than the module's own sample. For example, the surface brightness module selected
350,108 quasars, but 2,907,152 rows of `qso_candidates` carry host-galaxy parameters. Use
`source_selection_flags` (below) or the module's own flag to restrict to the eligible sample.
:::

### Which module selected a source

`source_selection_flags` is a bit mask recording the modules for which the source is eligible
([data model, `qso_candidates`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_qso_candidates.html),
[data model, `galaxy_candidates`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_galaxy_candidates.html)):

| Bit | `qso_candidates` | `galaxy_candidates` |
| --- | --- | --- |
| 0 | In `gaia_crf4` (Gaia-CRF4) | Eligible for the surface brightness module |
| 1 | In `frame_rotator_source`, used for orientation or spin | In `galaxy_morphology_input_list` |
| 2 | Eligible for the surface brightness module | Eligible for Vari-Classification |
| 3 | In `qso_morphology_input_list` | Eligible for DSC |
| 4 | Eligible for Vari-Classification | Eligible for the UGC redshift |
| 5 | Eligible for SOS AGN (Vari-AGN) | UGC classification, not applicable in DR4 |
| 6 | Eligible for DSC | OA, no source selected in DR4 |
| 7 | Eligible for the QSOC redshift | UCA, no source selected in DR4 |
| 8 | QSOC classification, not applicable in DR4 | — |
| 9, 10 | OA and UCA, no source selected in DR4 | — |

A bit $k$ is tested in ADQL with `MOD`, as in the archive's own example
([writing queries, example 1.10](https://www.cosmos.esa.int/web/gaia-users/archive/writing-queries)):

```sql
SELECT source_id FROM gaiadr4.qso_candidates
WHERE MOD(source_selection_flags, POWER(2, 6+1)) - MOD(source_selection_flags, POWER(2, 6)) != 0
  AND classlabel_oa NOT ILIKE '%star%'
```

## Column groups

| Group | Main columns | Table | Source module and reference |
| --- | --- | --- | --- |
| Classification | `classprob_dsc_combmod_quasar`, `classprob_dsc_combmod_galaxy`, `classlabel_dsc`, `classlabel_dsc_joint`, `flags_dsc`, `classlabel_oa`, `classlabel_uca` | both | DSC, OA, UCA ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.1–4.2.2, p. 8–9) |
| Variability class | `vari_best_class_name`, `vari_best_class_prob` | both | Vari-Classification ([variability](../core/variability.md)) |
| Quasar variability | `fractional_variability_g`, `structure_function_index`, `qso_variability`, `non_qso_variability`, `vari_agn_membership_score` | `qso_candidates` | Vari-AGN ([Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md); [variable AGN](variable_agn.md)) |
| Quasar redshift | `redshift_qsoc` and `_lower`, `_upper` (16th and 84th percentiles), `redshiftalt_qsoc`, `zscore_qsoc`, `ccfratio_qsoc`, `flags_qsoc`, `gmag_qsoc` | `qso_candidates` | QSOC |
| Galaxy redshift | `redshift_ugc` and `_lower`, `_upper` (95% prediction interval) | `galaxy_candidates` | UGC |
| Morphology | Sérsic, de Vaucouleurs and bulge-plus-disc parameters; quasar host parameters, `host_galaxy_detected`, `host_galaxy_flag` | both | Surface brightness ([galaxy morphology](galaxy_morphology.md)) |
| Reference frame | `gaia_crf_source` | `qso_candidates` | Gaia-CRF4 |

Two flags need care. `vari_agn_membership_score` lies between 0 and 1 but "is not a probability"
([data model, `qso_candidates`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_qso_candidates.html)).
`flags_qsoc` is a bit mask: 1 `Z_AMBIGUOUS`, 2 `LOWCCFRATIO`, 4 `LOWZSCORE`, 8 `NOTOPTIMAL`,
16 `BADSPEC` (fewer than 10 transits or $G>20.5$), 32, 64 and 128 for missing $G$, $G_{BP}$ and
$G_{RP}$, 256 `BADSPECBP`, and further bits listed in the data model.

## Redshifts

- **QSOC** fits the BP/RP spectra of quasar candidates over $0<z<6.3891$ and gives a second
  solution, `redshiftalt_qsoc`. Against Milliquas v8, 76.7% of a random 10% of the common sources
  have $|\Delta z|<0.1$, and 91.3% at $G<20$. Failures come from emission-line confusion, from
  constant predictions near $z\approx0.5$ and $z\approx1$ where one line is covered, and from false
  predictions at $1\lesssim z\lesssim2$ for $G>20.7$
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Sect. 4.2.3, p. 9–10).
  A redshift correction file is provided and should be applied (Sect. 5.5, p. 19).
- **UGC** is a support vector machine trained on BP/RP spectra. It gives 6.4 million galaxy
  redshifts up to $z=0.6$, with a distribution peaking near $z\approx0.18$. Above about 0.35,
  misclassified stars and quasars and high-extinction regions produce spurious features
  (Sect. 4.2.3, p. 10–11). The data model describes `redshift_ugc` as the mean of 11 regression
  models and asks for caution above about 0.35–0.4.
- `grav_lens_redshift` holds the "unfiltered and non-validated" redshifts of lens-candidate
  components (Sect. 4.2.3, p. 11).

## Purer samples

The documentation forms purer samples from the union of the modules that aimed at purity
([Sect. 17.5](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_exploitation/)).
The queries below are copied from the
[archive query examples](https://www.cosmos.esa.int/web/gaia-users/archive/writing-queries); the
documentation prints the same queries with typographic quotes, which ADQL does not accept.

Quasars: Gaia-CRF4, surface brightness hosts, DSC joint label, Vari-Classification and Vari-AGN.
The query returns 2,919,816 sources; Vari-AGN adds only 14 of them. The brightest are 3C 273
($G=12.87$), IRAS 09149−6206 (12.94) and NGC 4151 (13.37). The surface brightness sample
"should be considered mostly a catalogue of (confirmed and candidate) host galaxies"
([Sect. 17.5.1](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_exploitation/ssec_cu3qso_exploitation_qso.html)).

```sql
SELECT *
FROM gaiadr4.qso_candidates
WHERE (gaia_crf_source = 'True'
    OR host_galaxy_flag != 4
    OR classlabel_dsc_joint = 'quasar'
    OR vari_best_class_name = 'AGN'
    OR fractional_variability_g IS NOT NULL)
```

Galaxies: Vari-Classification, surface brightness, DSC joint label and UGC. The query returns
6,967,282 sources, 330,268 of which are also in the purer quasar sample
([Sect. 17.5.2](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_exploitation/ssec_cu3qso_exploitation_gal.html)).

```sql
SELECT *
FROM gaiadr4.galaxy_candidates
WHERE (vari_best_class_name = 'GALAXY'
    OR MOD(source_selection_flags, 2) != 0
    OR classlabel_dsc_joint = 'galaxy'
    OR redshift_ugc IS NOT NULL)
```

For a quasar sample selected on astrometric criteria alone, the documentation suggests keeping
only the Gaia-CRF4 sources. For stricter DSC and QSOC selections it points to Sect. 16.4.7.1 of
the documentation and to Jamal & Bailer-Jones (2026, A&A 711, A62), which is not among the
papers held locally.

## Gaia-CRF4 and the frame rotator

- `gaia_crf4` "contains information about the QSO candidates considered for Gaia CRF4, plus a
  flag for each source indicating whether it is an actual member": `in_crf4`. It also gives
  `source_category` (sub-populations such as lensed quasars, quasars with traces of a host, and
  sources classified as galaxies by a Gaia module), `in_crf3`, `in_dr3_astrometric_selection`,
  `source_id_dr3` and `found_in_catalogue`
  ([data model, `gaia_crf4`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_reference_frame/ssec_dm_gaia_crf4.html)).
  The table has 4,196,349 rows ([DR4 content](https://www.cosmos.esa.int/web/gaia/dr4)).
- `found_in_catalogue` is a bit mask over the quasar catalogues of Table 4.6 of the
  documentation: ICRF3, OCARS, the DR3 astrometric selection, DESI, SDSS DR16Q, Gaia–unWISE,
  Milliquas v8, Quaia, eROSITA, LAMOST DR11 and others, plus the Gaia modules (bits 41–46) and
  the GRaL26 lens catalogue (bit 47); the identifiers in each catalogue are in
  `gaia_crf4_external_names`
  ([Sect. 4.4.8](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu3ast/sec_cu3ast_proc/ssec_cu3ast_cali_crf4.html)).
- The frame was fixed with 1,874,286 quasars for the rotation and 2835 ICRF3 sources for the
  orientation, listed in `frame_rotator_source`
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.4.1, p. 6).
- The median parallax of Gaia-CRF4 quasars is $-46$ µas, which sets the global parallax zero
  point ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.5, p. 31;
  [parallax zero point](../core/parallax_zero_point.md)).
- The CRF4 paper (Gaia Collaboration et al. 2026h) is listed as expected in 2027
  ([DR4 papers](https://www.cosmos.esa.int/web/gaia/dr4-papers)).

:::{warning}
`source_id_dr3` in `gaia_crf4` is wrong for 10,119 sources, which do not exist in DR3
([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)). Match to DR3 through
`dr3_neighbourhood` instead.
:::

## Gravitational-lens search

The GravLens chain gathers all detections within 7″ of each quasar candidate, clusters them into
components with DBSCAN (at least three detections), and compares the mean BP/RP spectra of the
components when 2 to 6 are found
([Sect. 14.1](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4eoenv/sec_cu4eoenv_intro/)).
It redoes its own source identification with looser quality filters than the release, so it
finds faint components that are not in `gaia_source`. Its tables
([Sect. 14.5](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4eoenv/sec_cu4eoenv_data_product/),
row counts from [DR4 content](https://www.cosmos.esa.int/web/gaia/dr4)):

| Table | Content | Rows |
| --- | --- | --- |
| `grav_lens_input_list` | Input quasar candidates and one origin catalogue each | 4 583 376 |
| `grav_lens_component` | Components: positions, fluxes, `gaia_source` match | 7 286 992 |
| `grav_lens_combination` | Multiplets and their BP/RP spectral comparison | 4 016 822 |
| `grav_lens_observation` | Transit-level data | 329 166 843 |
| `grav_lens_outlier` | Observations not assigned to a component | 35 712 643 |
| `grav_lens_redshift` | QSOC and UGC redshifts of matched components | 6 109 832 |
| `grav_lens_xp_mean_spectrum` | Mean BP/RP spectra of components (DataLink) | 3 016 406 |

:::{note}
Our inference: the 7″ component catalogue is also a census of faint companions and
neighbours around quasars and compact galaxies, built with looser filters than `gaia_source`.
:::

## Caveats

- **Purity.** The full tables include many stars, by design. DSC and QSOC are the most
  contaminated selections (overlaps above).
- **Parallaxes of structured sources.** Subsets of Gaia-CRF4 or other quasars and galaxies
  selected by `astrometric_gof_al`, the (BP+RP)/G flux ratio, `sea_env_flag` or
  `host_galaxy_detected` often show corrected parallaxes "significantly negative, typically by
  100 or more microarcsec", about 10–20% of a single source's parallax error; the effect is likely
  due to host-galaxy flux and its mechanism is not understood
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)). Quasars with
  `astrometric_gof_al` > 3 have a mean corrected parallax of $-14.0\pm0.8$ µas, and 52% of them are
  classified as galaxies
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 16).
- **Spurious motions of galaxies.** Galaxies show spurious parallaxes up to 30 mas and proper
  motions up to 100 mas yr⁻¹
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 3.4, p. 5).
  Do not reject galaxy candidates on a significant parallax or proper motion alone.
- **Variability of galaxies.** Galaxies look variable because of scan-angle-dependent signals;
  `GALAXY` is the third most common class among variable sources with
  $|$`phot_g_corr_ipd`$|>0.8$
  ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.2–4.4, p. 8–11).
- **Scanning-law periods in AGN.** AGN light curves can show peaks at scanning-law frequencies;
  this is a flag for inspection, not a reason for rejection; use `spurious_signal`
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- **Overlap of the two tables.** A source can be in both tables with conflicting labels. Of the
  475,489 common sources, the Combmod DSC label is 'galaxy' for 272,431 and 'quasar' for 11,649
  ([Sect. 17.4.7](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_char/ssec_cu3qso_common.html)).

## Recommended practice

:::{tip}
Our suggestions, not Gaia recommendations:

- Start from the purer queries above and decide per science case whether a module's eligibility
  (`source_selection_flags`) or its label is the better criterion.
- For a sample of quasars as astrometric references, keep `in_crf4 = 'true'` sources and avoid
  selecting them on `astrometric_gof_al`, `sea_env_flag` or host detection (see the parallax
  caveat).
- To remove extragalactic objects from a stellar or compact-object sample, reject sources in
  either table only after checking which module put them there: a DSC-only entry is weak
  evidence, a Gaia-CRF4 or UGC entry is strong. Creevey et al. (2026, Sect. 5.1, p. 18) give the
  same advice for stellar samples.
- Re-measure every count quoted here with the archive before relying on it; the counts above
  are the documentation's.
:::

## Open questions

- The rule "All sources from `gaia_crf4`" (Table 17.1) and the count 2,827,696 imply that only
  `in_crf4 = 'true'` rows are selected, while `gaia_crf4` has 4,196,349 rows. To be checked with
  `SELECT in_crf4, COUNT(*) FROM gaiadr4.gaia_crf4 GROUP BY in_crf4` (the anonymous archive queue
  was full on 2026-12-02).
- QSOC reports 4.7 million redshifts in the text and "6" million in Table 2 of Creevey et al.
  (2026); the documentation lists 4,728,420 featured QSOC rows.
- Purity and completeness of DSC are given in Jamal & Bailer-Jones (2026), not held locally.

## Sources

- [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md): DSC, QSOC, UGC, OA, UCA.
- [Carnerero et al. 2026](../references/papers/carnerero2026_variable_agn.md): Vari-AGN.
- [Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md): surface brightness profiles.
- [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md): frame rotator, quasar parallaxes.
- [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md): quasar parallax residuals.
- [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md): spurious variability of galaxies.
- DR4 documentation, Chapter 17, Integrated extragalactic tables:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/> (read 2026-12-02).
- DR4 documentation, Chapter 14, environment of quasars and lens search:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4eoenv/>.
- DR4 documentation, Sect. 4.4.8, construction of Gaia-CRF4.
- DR4 data model, Sect. 25.9 (extragalactic) and 25.13 (reference frame).
- Archive query examples: <https://www.cosmos.esa.int/web/gaia-users/archive/writing-queries>.
- DR4 content and known issues: <https://www.cosmos.esa.int/web/gaia/dr4>,
  <https://www.cosmos.esa.int/web/gaia/dr4-known-issues>.
