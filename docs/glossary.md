# Glossary

What do the Gaia acronyms and terms on these pages mean? Each entry gives the expansion from the
official Gaia acronym list and, where the pages need it, what the term means for a DR4 user with
the page that explains it.

The expansions are copied from the
[Gaia acronym list](https://gaia.esac.esa.int/gpdb/glossary.txt) (last updated 3 September 2025,
read 2026-12-02), to which the DR4 documentation refers for acronyms. Explanations cite the page
where the term is used.

## Instrument and observations

| Term | Expansion | Meaning for a DR4 user |
| --- | --- | --- |
| AL, AC | ALong scan, ACross scan (direction) | The two directions on the focal plane. Many windows are one-dimensional and measure the position along scan only ([photometry](core/photometry.md)) |
| AF | Astrometric Field | The CCDs that measure positions and G fluxes; `raw_g_mean_mag` uses AF2 to AF9 ([photometry](core/photometry.md)) |
| SM | Sky Mapper | The CCDs that detect sources on board; read out in full in SIF mode ([crowded fields](core/crowded_fields.md)) |
| BP, RP, XP | Blue Photometer, Red Photometer; XP is the "generic name for Blue or Red Photometer" | The low-resolution prism spectra and their integrated fluxes $G_{BP}$ and $G_{RP}$ ([photometry](core/photometry.md), [spectroscopy](core/spectroscopy.md)) |
| RVS | Radial Velocity Spectrometer | Medium-resolution spectra and radial velocities of bright stars ([spectroscopy](core/spectroscopy.md)) |
| CCD | Charge-Coupled Device | — |
| FoV | Field of View (also denoted FOV) | Gaia has two fields of view; a "field-of-view transit" is one passage of a source across the focal plane ([data access](release/data_access.md)) |
| VPU | Video Processing Unit | The on-board unit that detects sources and gives the on-board magnitude ([photometry](core/photometry.md)) |
| SIF | Service Interface Function | A mode that reads out whole SM images; source of the crowded-field data ([crowded fields](core/crowded_fields.md)) |
| OBMT | On-Board Mission Timeline | The spacecraft clock used to time observations |

## Processing

| Term | Expansion | Meaning for a DR4 user |
| --- | --- | --- |
| DPAC, CU | Data Processing and Analysis Consortium; Coordination Unit (in DPAC) | The consortium that produced the release, organised in coordination units |
| IDU | Intermediate Data Update | The processing that cross-matches detections and fits images ([photometry](core/photometry.md)) |
| IPD | Image Parameter Determination | The fit of a line- or point-spread function to a window that gives position and flux; the `ipd_*` columns describe its quality ([extended and compact sources](extragalactic/extended_sources.md)) |
| LSF, PSF | Line Spread Function, Point Spread Function | The image profile models used by IPD |
| AGIS | Astrometric Global Iterative Solution | The core astrometric solution; all its results are in `all_source_astrometry` ([astrometry](core/astrometry.md)) |
| PhotPipe | Photometric Pipeline | The source of `all_source_photometry` ([photometry](core/photometry.md)) |
| SEA, SEAPipe | Source Environment Analysis | The pipeline that resolves companions and flags extended sources (`gaia_source_environment`, `sea_env_flag`) ([extended and compact sources](extragalactic/extended_sources.md)) |
| CF | Crowded Field | The dedicated processing of SIF images of nine dense regions ([crowded fields](core/crowded_fields.md)) |
| NSS | Non-Single Star | Binary and multiple-star solutions ([non-single stars](core/non_single_stars.md)) |
| SOS | Specific Object Studies | Dedicated variability pipelines, for example for Cepheids or AGN ([variability](core/variability.md)) |
| GVD | General Variability Detection | The first variability step; source of `gvd_probability` ([variability](core/variability.md)) |
| SSO | Solar-System Object | — |

## Classification and astrophysical parameters

| Term | Expansion | Meaning for a DR4 user |
| --- | --- | --- |
| AP, Apsis | Astrophysical Parameter; Astrophysical ParameterS Inference System (CU8) | The set of modules that classify sources and estimate their parameters ([astrophysical parameters](core/astrophysical_parameters.md)) |
| DSC | Discrete Source Classification (Classifier) | Probabilities of star, galaxy and quasar ([astrophysical parameters](core/astrophysical_parameters.md)) |
| QSOC | QSO Classifier | Quasar redshifts from BP/RP spectra ([galaxy and quasar candidates](extragalactic/galaxy_quasar_candidates.md)) |
| UGC | Unresolved-Galaxy Classifier | Galaxy redshifts from BP/RP spectra ([galaxy and quasar candidates](extragalactic/galaxy_quasar_candidates.md)) |
| OA, UCA | Outlier Analysis; Unsupervised Classification Analysis | Unsupervised self-organising maps; the DR4 software page counts 1.28 billion sources classified by UCA and 139 million by OA ([DR4 software tools](https://www.cosmos.esa.int/web/gaia/dr4-software-tools)) |
| GSP | General Stellar Parameteriser | GSP-Phot works on BP/RP spectra, GSP-Spec on RVS spectra ([astrophysical parameters](core/astrophysical_parameters.md)) |
| ESP-HS, ESP-ELS, ESP-CS, ESP-UCD | Extended Stellar Parametrizer for Hot Stars, Emission-Line Stars, Cool Stars, Ultra Cool Dwarfs | Specialised stellar modules ([astrophysical parameters](core/astrophysical_parameters.md)) |
| FLAME | Final Luminosity, Age, and Mass Estimator | — |
| MSC | Multiple-Star Classifier | — |
| TGE | Total Galactic Extinction | Extinction through the whole Galaxy; the DR4 software page offers a tool for its HEALPix maps at levels 6 to 11 ([DR4 software tools](https://www.cosmos.esa.int/web/gaia/dr4-software-tools)) |
| AGN, QSO | Active Galactic Nucleus; Quasi-Stellar Object | — |

## Catalogue and archive

| Term | Meaning | Source |
| --- | --- | --- |
| `source_id`, designation | The DR4 identifier, and the string "Gaia DR4 " followed by it | [Data access](release/data_access.md) |
| `*_origin` columns | Name the table that supplied a value in the consolidated `gaia_source` | [Photometry](core/photometry.md), [astrometry](core/astrometry.md) |
| Six-parameter, two-parameter solution | Position, parallax, proper motion and pseudocolour; or position only | [Astrometry](core/astrometry.md) |
| RUWE, UWE | Re-normalised UWE; Unit-Weight Error (acronym list). Redefined in DR4; `astrometric_gof_al` is recommended instead | [Astrometry](core/astrometry.md) |
| Gaia-CRF4 | The fourth Gaia celestial reference frame, realised by quasar-like sources (`gaia_crf4`) | [Galaxy and quasar candidates](extragalactic/galaxy_quasar_candidates.md) |
| ICRS, TCB, J2017.5 | The reference system, the time scale (Barycentric Coordinate Time) and the reference epoch of DR4 positions | [Release overview](release/overview.md) |
| E/DR3 | Gaia Early Data Release 3 and Data Release 3, written together in the `dr3_neighbourhood` data model | [Data access](release/data_access.md) |
| "Selected" and "featured" | In the candidate tables, the sources a module selected, and the rows that carry the module's results | [Galaxy and quasar candidates](extragalactic/galaxy_quasar_candidates.md) |
| GUM, GUMS | Gaia Universe Model (Snapshot); the `gum_*` tables are simulated sources, not observations | [DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4) |
| TAP, ADQL, DataLink | The table-query protocol, its query language, and the protocol for per-source products | [Data access](release/data_access.md) |
| HEALPix region | One of the 1,788 sky tiles of the bulk download | [Data access](release/data_access.md) |

## Sources

- Gaia acronym list: <https://gaia.esac.esa.int/gpdb/glossary.txt> (read 2026-12-02).
- DR4 documentation, Acronyms:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_acronyms/>.
- DR4 software tools: <https://www.cosmos.esa.int/web/gaia/dr4-software-tools>.
- The topic pages linked in each row.
