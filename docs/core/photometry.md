# Photometry

Where are the DR4 G, BP and RP fluxes, which processing produced the values in `gaia_source`,
which flags say that a value cannot be trusted, and what changed since DR3? This page is for
anyone who uses Gaia magnitudes or colours, including users of faint or extended sources. The DR4
photometry papers are expected in 2027 ([bibliography](../references/index.md)), so the page rests
on the DR4 data model and Chapter 5 of the DR4 documentation.

## In short

- The magnitudes in the archive were computed with a preliminary passband set (v3.4); the official
  DR4 photometric system is v3.5. Add +0.0036 mag to G and +0.0060 mag to $G_{BP}$; $G_{RP}$ is
  unchanged. Fluxes in e⁻ s⁻¹ need no correction
  ([documentation Sect. 5.4.2.3](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu5pho/cu5pho_sec_photProc/cu5pho_sssec_extPhotCal.html)).
- `gaia_source` photometry is consolidated from several pipelines; `g_photometry_origin` and
  `colour_origin` name the table each value comes from.
- `phot_bp_rp_excess_factor` no longer exists. Compute the flux ratio
  $(F_{BP}+F_{RP})/F_G$ yourself where you used it in DR3.
- `unreliable_g_photometry` in `gaia_source` and `unreliable_g` in `all_source_photometry` follow
  different rules and disagree for about 9 million sources ([known issues](../release/known_issues.md)).
- Light curves for all sources are published through DataLink (`epoch_photometry`,
  121,845,163,512 rows); their errors need the published renormalisation.

## Where the photometry is

| Table | Rows | Content | Access |
| --- | --- | --- | --- |
| `gaia_source` | 2,000,033,276 | Consolidated mean G, BP, RP and `bp_rp`, with origin flags | TAP |
| `all_source_photometry` | 2,793,009,568 | PhotPipe photometry for nearly all sources: `bp_g`, `g_rp`, `nu_eff`, BP/RP blending counters, flux statistics, variability indicators | TAP |
| `epoch_photometry` | 121,845,163,512 | G, BP, RP per field-of-view transit | DataLink |
| `epoch_photometry_ccd` | 121,845,163,512 | G per CCD transit | DataLink |
| `synthetic_photometry_gspc` | 566,546,415 | Standardised synthetic photometry from mean BP/RP spectra | TAP |
| `xp_continuous_mean_spectrum` | 1,824,229,813 | Mean BP/RP spectra (basis-function coefficients) | DataLink |
| `xp_summary` | 1,824,229,813 | Auxiliary information on each mean BP/RP spectrum | TAP |

Rows, content and access are from the [DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4)
as recorded in `records/dr4_archive_tables.csv`. `all_source_photometry` excludes the sources found
only by the crowded-field and source-environment pipelines. In DR3 the mean BP/RP spectra were a
TAP table; in DR4 they are a DataLink product.

## Photometric system and zero points

| Quantity | $G$ | $G_{BP}$ | $G_{RP}$ |
| --- | --- | --- | --- |
| VEGAMAG zero point, v3.5 (official) | 25.6273 | 25.3373 | 24.7747 |
| VEGAMAG zero point, v3.4 (used for the archive) | 25.6237 | 25.3313 | 24.7747 |
| Additive correction to archive magnitudes | +0.0036 | +0.0060 | 0.0000 |
| AB zero point, v3.5 | 25.7188 | 25.3228 | 25.1275 |
| Pivot wavelength (nm) | 621.37 | 511.93 | 779.13 |
| FWHM (nm) | 431.30 | 267.90 | 307.40 |

Values from Tables 5.1 and 5.2 of the
[documentation, Sect. 5.4.2](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu5pho/cu5pho_sec_photProc/cu5pho_sssec_extPhotCal.html).
The Vega reference is the CALSPEC spectrum `alpha_lyr_stis_011.fits` normalised to $V = 0.03$.
The passbands were fitted to stars at $|b| > 20°$ with $\varpi/\sigma_\varpi > 10$ and
$11 < G < 16$. Magnitudes carry no errors because the error distribution is symmetric only in
flux; use the flux errors ([data model, `gaia_source`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)).

To convert a flux in e⁻ s⁻¹ to an AB magnitude, use $m_{AB} = -2.5\log_{10} F + ZP_{AB}$ with the
v3.5 AB zero points; this is the standard definition, not a formula printed in the documentation.

## Where each `gaia_source` value comes from

`g_photometry_origin` names the table that supplied the G photometry
([data model, `gaia_source`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)):

| Value | Meaning |
| --- | --- |
| `all_source_photometry` | Single-star photometry from PhotPipe |
| `gaia_source_environment` | Single-star photometry from the source environment analysis (SEAPipe) |
| `crowded_field_source` | Single-star photometry from the crowded-field analysis |
| `vari_cepheid`, `vari_rrlyrae`, `vari_eclipsing_binary` | Photometry from a variability model |
| `all_source_astrometry` | An approximate on-board or IDU magnitude, used when the PhotPipe solution has `phot_proc_flag` 4 or 8 and $G_{BP}-G_{RP} < -1$, or $\nu_{eff} > 3$, or $G > 23$ |

`colour_origin` does the same for BP and RP, with the values `all_source_photometry`,
`vari_cepheid` and `vari_rrlyrae`. When the G photometry comes from SEAPipe or the crowded-field
analysis, `winning_source_id_phot` gives the identifier of the source in that table, which differs
from `source_id`.

:::{warning}
For galaxies and resolved hosts, the G value in `gaia_source` may come from a different pipeline,
and a different source identifier, than the astrometry of the same row. Check
`g_photometry_origin` and `astrometry_origin` before comparing fluxes across a sample; see
[extended and compact sources](../extragalactic/extended_sources.md).
:::

## Reliability flags

| Flag | Table | Definition (data model) |
| --- | --- | --- |
| `unreliable_g_photometry` | `gaia_source` | True when `phot_g_n_obs < 10` |
| `unreliable_g` | `all_source_photometry` | "(phot_proc_flag == 4) or (phot_proc_flag == 8) and ((bp_rp < -1 or nu_eff > 3) or phot_g_mean_mag > 23)" |
| `unreliable_bp` | `all_source_photometry` | "(phot_proc_flag == 8) and phot_bp_n_obs < 4 and phot_bp_mean_mag < 14"; `phot_bp_n_obs` in `gaia_source` is then null |
| `unreliable_rp` | `all_source_photometry` | Same as BP, for RP |

The `unreliable_g` definition is copied from the `all_source_photometry` data model; the
`g_photometry_origin` entry of the `gaia_source` data model groups the same condition as
"`phot_proc_flag` is 4 or 8 AND (`bp_rp` < −1 OR `nu_eff` > 3 OR `phot_g_mean_mag` > 23)". The two
G flags disagree for almost 9 million sources by design and for nearly 33 thousand by mistake
([known issues](../release/known_issues.md)).

`phot_proc_flag` encodes, for G only in `gaia_source`: bit 0, calibrator; bit 1, primary source;
bit 2, nominal treatment with full colour information from synthetic photometry; bit 3, incomplete
colour treatment; bit 4, default colour adopted. It is 0 when the G photometry comes from a
variability model, SEAPipe or the crowded-field analysis.

For just under 43 million sources PhotPipe produced no calibrated photometry; only
`raw_g_mean_mag` is filled in `all_source_photometry`, and `phot_g_n_obs` is 0
([data model, `all_source_photometry`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_photometry.html)).

## What changed since DR3

| DR3 | DR4 |
| --- | --- |
| `phot_bp_rp_excess_factor` in `gaia_source`, with the Riello et al. (2021) colour correction | Not published; compute $(F_{BP}+F_{RP})/F_G$ from the mean fluxes |
| `bp_g`, `g_rp` in `gaia_source` | Only in `all_source_photometry`; `gaia_source` keeps `bp_rp` |
| `phot_bp_n_contaminated_transits`, `phot_bp_n_blended_transits` in `gaia_source` | In `all_source_photometry`, with new counters of de-blended and reconstructed transits |
| One photometric pipeline | Several; see `g_photometry_origin` and `colour_origin` |
| Epoch photometry for variables only | Epoch photometry for all sources |

The G flux of each CCD transit is the integrated flux of a fit with calibrated line- and
point-spread functions ([documentation Sect. 5.1.2](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu5pho/sec_cu5pho_intro/cu5pho_ssec_inputData.html)),
while BP and RP are integrated fluxes over their windows (data model).

:::{note}
Our inference, not a Gaia statement: for a galaxy the profile fit misses extended light that the
BP and RP windows collect, so the flux ratio remains an extension indicator, as in DR3. The DR4
known issues list "(BP+RP)/G flux ratio" among the statistics sensitive to source structure. Its
DR3 colour correction does not apply to DR4, and no DR4 calibration of it has been published.
:::

## Epoch photometry

Epoch photometry per field-of-view transit (G, BP, RP) and per CCD (G) is a DataLink product
(`EPOCH_PHOTOMETRY` and `EPOCH_PHOTOMETRY_CCD`; [data access](../release/data_access.md)). Its
errors must be renormalised with the coefficients the ESA page publishes as auxiliary data
([known issues](../release/known_issues.md)). For variability products, see
[variability](variability.md).

## Synthetic photometry

`synthetic_photometry_gspc` holds standardised synthetic photometry in the Johnson–Kron–Cousins
(UBVRI), SDSS (ugriz) and HST ACS/WFC (F606W, F814W) systems for a selected list of sources. The
known issues add three caveats: JKC B was computed only for $0.5 \le G_{BP}-G_{RP} \le 2.8$, so
many blue sources have none; Pan-STARRS1 and DES photometry are on Zenodo, not in the archive; and
the standard stars were selected with preliminary variability and binary results
([known issues](../release/known_issues.md)).

## Example query

Our own query, not run: the anonymous archive queue was full on release day. It returns the
photometry, its provenance and both G flags for a small cone, and the flux ratio that replaces the
DR3 excess factor.

```sql
SELECT gs.source_id, gs.phot_g_mean_mag, gs.bp_rp, gs.g_photometry_origin, gs.colour_origin,
       gs.phot_g_n_obs, gs.unreliable_g_photometry, asp.unreliable_g, asp.phot_proc_flag,
       (gs.phot_bp_mean_flux + gs.phot_rp_mean_flux) / gs.phot_g_mean_flux AS flux_ratio_bp_rp_g,
       asp.phot_bp_n_blended_transits, asp.phot_rp_n_blended_transits
FROM gaiadr4.gaia_source AS gs
JOIN gaiadr4.all_source_photometry AS asp USING (source_id)
WHERE DISTANCE(POINT(201.365, -43.019), POINT(gs.ra, gs.dec)) < 0.2
```

## Open questions

- The DR4 photometric content paper and the BP/RP calibration paper are expected in 2027; the
  magnitude dependence of the photometric precision and the known systematics are not yet
  documented here.
- The BP and RP window sizes are not stated in the DR4 sections read for this page.

## Sources

- DR4 documentation, Sect. 5.4.2, Photometric external calibration:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu5pho/cu5pho_sec_photProc/cu5pho_sssec_extPhotCal.html>
  (read 2026-12-02).
- Data model, `gaia_source`:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html>.
- Data model, `all_source_photometry`:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_photometry.html>.
- [Known issues](../release/known_issues.md); DR4 content page <https://www.cosmos.esa.int/web/gaia/dr4>.
- DR4 documentation, Sect. 5.1.2, Properties of the input data:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_cu5pho/sec_cu5pho_intro/cu5pho_ssec_inputData.html>.
- Riello et al. 2021, listed in the [bibliography](../references/index.md).
