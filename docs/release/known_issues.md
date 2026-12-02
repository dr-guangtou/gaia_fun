# Known issues

Which errors in the released DR4 tables does the Gaia team already know about, and which of them
affect an analysis? This page groups the official known issues by topic, gives the numbers and
the corrective queries from the official list, and marks the issues that matter for
extragalactic work. The list on the ESA page grows after the release; check it before publishing
a result.

## In short

- The official list ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues),
  read 2026-12-02) has 35 entries on release day, all dated 2 December 2026.
- Three entries change how extragalactic samples behave: the large negative corrected parallaxes
  of quasars and galaxies selected by structure-sensitive statistics, the 10,119 wrong DR3
  identifiers in `gaia_crf4`, and the inconsistent unreliable-G flag.
- Several entries remove values that a user would expect in `gaia_source`: nearly 3 million
  binaries have no parallax or proper motion there, and 71,213 sources have the wrong
  astrophysical parameters. Both have recovery queries.
- Some flags cannot be used as filters: `has_epoch_rv` in `all_source_flags`,
  `has_epoch_photometry` in `crowded_field_source` and `matched` in `gaia_source_environment`.

## Issues that matter for extragalactic work

| Issue | What the documentation states | Consequence |
| --- | --- | --- |
| Large negative parallaxes of quasars and galaxies | Gaia-CRF4 corrected parallaxes (`parallax` minus `tentative_parallax_bias`) centre on 0, but subsets selected by "statistics and flags sensitive to source structure" (`astrometric_gof_al`, (BP+RP)/G flux ratio, `sea_env_flag`, `host_galaxy_detected`) have a mean or median "typically by 100 or more microarcsec" negative. A weaker trend appears against external redshift below 1. "The underlying property seems to be the presence of significant flux from the host galaxy"; the mechanism is not understood. The effect is "typically not greater than 10-20% of the random parallax error" | Do not use the corrected parallax of a resolved host or an extended source as a zero-parallax reference; see [extended and compact sources](../extragalactic/extended_sources.md) and [parallax zero point](../core/parallax_zero_point.md) |
| Wrong DR3 identifiers in Gaia-CRF4 | "Due to a processing error the 'source_ids' for 10,119 sources are wrong and don't exist at all in Gaia DR3"; the list is attached to the ESA page | Exclude those rows when matching `gaia_crf4` to DR3; see [galaxy and quasar candidates](../extragalactic/galaxy_quasar_candidates.md) |
| Unreliable G flag differs between tables | For almost 9 million sources `unreliable_g_photometry` is true in `gaia_source` but `unreliable_g` is false in `all_source_photometry`; these have fewer than 10 G-band CCD observations. For nearly 33 thousand sources the reverse holds, which is "a mistake in the final 'gaia_source' table" | Faint galaxies have few G observations; check both flags; see [photometry](../core/photometry.md) |
| Synthetic photometry gaps | JKC B was computed for $G_{BP}-G_{RP}$ in [0.5, 2.8] instead of [-0.5, 2.8], so many blue sources have no B; Pan-STARRS1 grizy and DES grizY are missing from `synthetic_photometry_gspc` and are on Zenodo | Blue quasars lack JKC B in the archive table; see [photometry](../core/photometry.md) |

The documentation names the Gaia-CRF4 column `source_in_dr3`; the `gaia_crf4` data model calls it
`source_id_dr3`. We use the data-model name.

## Consolidation and astrometry

| Issue | Numbers | What to do |
| --- | --- | --- |
| Duplicate sources in `gaia_source` | Sources within 120 mas are duplicates and none should be in `gaia_source`, yet 118,920 pairs are. 87,970 pairs come from SEAPipe and crowded-field sources added without a mutual check (`both_in_gaia_source = 'true'` in `crowded_field_source_environment_match`); "nearly 20 thousand" moved below 120 mas when another module's astrometry replaced theirs; about 8 thousand pairs have separation exactly zero (several main-catalogue sources share one crowded-field solution) | Remove pairs closer than 120 mas before counting sources or studying close pairs |
| Missing parallax and proper motion for binaries | All 2,995,624 `JerkColour`, 539,790 `OrbitalPoorlyConstrained` and 1,108 `AstroSpectroSB2` solutions have null parallax and proper motion in `gaia_source`; `astrometric_params` gives the expected number of parameters, not the tabulated ones. Fewer than 20 DR3–DR4 matches failed as a result, among them omicron2 Eridani B | Recover the values from the NSS tables (query below); see [non-single stars](../core/non_single_stars.md) |

Sources affected by the missing binary astrometry, copied from the ESA page:

```sql
select source_id from gaiadr4.gaia_source
where astrometry_origin in ('nss_acceleration_astro','nss_two_body_orbit') and parallax is null
```

Recovery of their parallaxes and proper motions, copied from the ESA page:

```sql
select gs.source_id, accel.parallax, accel.pmra, accel.pmdec from gaiadr4.nss_acceleration_astro as accel
inner join gaiadr4.gaia_source as gs using(source_id)
where gs.astrometry_origin = 'nss_acceleration_astro' and accel.solution_type = 'JerkColour'
union
select gs.source_id, tbo.parallax, tbo.pmra, tbo.pmdec from gaiadr4.nss_two_body_orbit as tbo
inner join gaiadr4.gaia_source as gs using(source_id)
where gs.astrometry_origin = 'nss_two_body_orbit' and (tbo.solution_type = 'AstroSpectroSB2' or tbo.solution_type = 'OrbitalPoorlyConstrained')
```

## Source environment analysis (SEAPipe)

`gaia_source_environment` holds the sources found by the source environment analysis around
each parent source ([extended and compact sources](../extragalactic/extended_sources.md)).

| Issue | Numbers | What to do |
| --- | --- | --- |
| Zero parallax or proper motion | 21,584 sources with `astrometry_origin` 1 or 2 have a zero parallax (19,359 alone), `pmra` (1,608 alone), `pmdec` (615) or both parallax and `pmra` (2) | Treat exact zeros as missing |
| Spurious sources | 942 sources closer than 75 mas to another source of the table; no column identifies them; the list is attached to the ESA page | Remove them with the published list |
| Underestimated errors of secondary sources | Secondary sources are those not matched to the parent (primaries have `matched_to_parent` 1 or 2). Their parallax and proper-motion errors are correlated with those of the primaries and underestimated; "their formal errors cannot be trusted" | Do not use the formal errors of secondaries for significance tests |
| Wrong `matched` flag | `matched` is false for 7,965,000 sources that were matched to `all_source_astrometry` | Use `all_source_match` (query below) |

Sources with a wrong `matched` flag, copied from the ESA page:

```sql
select distinct(gse.source_id) from gaiadr4.gaia_source_environment as gse
inner join gaiadr4.all_source_match as asm on asm.sea_source_id = gse.source_id
where gse.matched = 'false'
```

## Photometry and images

| Issue | Numbers | What to do |
| --- | --- | --- |
| `has_epoch_photometry` false in `crowded_field_source` | Always false, though `crowded_field_epoch_photometry` exists for all crowded-field sources | Ignore the flag there; see [crowded fields](../core/crowded_fields.md) |
| Epoch photometry errors | The errors "need to be renormalized"; the coefficients are published as auxiliary data ("Gaia DR4 coefficients for photometric error renormalization") | Apply the coefficients before any variability test |
| Synthetic photometry from preliminary variability and NSS results | The standard stars in `synthetic_photometry_gspc` were selected before the final variability and NSS products existed | Remove variables and binaries with joins to the `vari_*` and `nss_*` tables |
| Empty residual images | In 51 sources the DataLink product `ResidualImage` has a `flux_map` of zeroes; the list is attached | Skip those sources |

## Spectroscopy, non-single stars and solar-system objects

| Issue | Numbers | What to do |
| --- | --- | --- |
| `has_epoch_rv` true for too many sources | True for 296,460,293 sources, but epoch RVs exist only for $G_{RVS}$ < 14, about 40 million sources | Add `all_source_rvs.external_apparent_grvs < 14`; see [spectroscopy](../core/spectroscopy.md) |
| `non_single_star` flag | Bits are not set for one combined model type | Search the NSS tables directly |
| Spurious entries in `rvs_two_body_orbit` | Some line-integral solutions used preliminary astrometric orbits that were revised or dropped; a CSV of exclusions is attached | Apply the exclusion list |
| Empty fields, bright sources, epoch flags, EclipsingSpectroSBx | Empty `nss_*` fields; bright-source solutions only in the `nss_*_supp` tables; missing epoch flags for some resolved binaries; excluded sources and component-swap corrections for EclipsingSpectroSBx | See [non-single stars](../core/non_single_stars.md) |
| Solar-system objects | `sso_observation.phase_angle` is in radians, not degrees; (433) Eros appears twice in `sso_source` | Convert the angle; remove the duplicate |

## Variability

| Issue | Numbers | What to do |
| --- | --- | --- |
| Null columns | Always null: `model_phot_multiband_info` in `vari_long_period_variable`; `reference_time_bp`, `reference_time_rp`, `fund_freq2` and `fund_freq2_error` in `vari_cepheid` and `vari_rrlyrae`; some errors are 0 while their parameter is set | Do not rely on these columns |
| Kepler footprint | Visible in the rotational-modulation sky map | Expect a selection pattern in that field |
| Scanning-law periods | Among 252,327,141 sources with at least 10 field-of-view transits and `gvd_probability` > 0.5, an excess of 40.9 million (16.2%) has a dominant period at or near a scan-law frequency; 30% of the 112,960,508 with a false-alarm probability below 1%. "A low false alarm probability therefore offers no protection"; a scan-law period alone is no reason to reject a source, since AGN and young stars are aperiodic | Check periods against the scan-law frequencies; see [variability](../core/variability.md) and [variable AGN](../extragalactic/variable_agn.md) |

## Astrophysical parameters

| Issue | Numbers | What to do |
| --- | --- | --- |
| Wrong parameters in `gaia_source` | For 71,213 sources `teff`, `logg`, `mh`, `ag` and `ebpminrp` came from ESP-HS (`ap_origin = 'ap_hot'`) although `flags_esphs` was not `'0'`; GSP-Phot values should have been used | Replace them with the query below |
| Missing ESP-ELS results | A pre-selection error rejected some sources (ESP-ELS covers G < 18.25); a supplementary dataset restores part of them | See [astrophysical parameters](../core/astrophysical_parameters.md) |
| H-alpha equivalent width in `ap_xp_epoch`; calibrated abundances without raw values in `ap_chem`; wrong time stamps in the AP epoch tables | Listed on the ESA page | Read the ESA entry before using these columns |

Replacement GSP-Phot parameters for the 71,213 sources. The ESA page prints the query against the
schema `user_dr4rc3`, a pre-release name; we replaced it with `gaiadr4` and kept the rest
verbatim, including the alias `ebpmingrp`:

```sql
SELECT
    gs.source_id,
    xp.teff_gspphot AS teff,
    xp.logg_gspphot AS logg,
    xp.mh_gspphot AS mh,
    xp.ag_gspphot AS ag,
    xp.ebpminrp_gspphot AS ebpmingrp
FROM gaiadr4.gaia_source AS gs
INNER JOIN gaiadr4.ap_hot AS hs ON hs.source_id = gs.source_id
INNER JOIN gaiadr4.ap_xp AS xp ON xp.source_id = gs.source_id
WHERE
    gs.ap_origin = 'ap_hot'
    AND hs.flags_esphs <> '0'
```

## Performance verification tables

| Issue | Numbers | What to do |
| --- | --- | --- |
| `gbms.dr3_source_id` | Should be null without a probable DR3 match but holds $-2^{63}$ (−9,223,372,036,854,775,808) | Treat that value as null |
| `lmc_smc_members` | `vx_prime_vlos` is wrong, `vz_prime_vlos` is missing, and the abundance columns (`h_alpha`, `alphafe`, `cafe`, `mgfe`, `nafe` with their `_lower` and `_upper` bounds) are empty | Do not use these columns; see [Local Group](../extragalactic/local_group.md) |

:::{tip}
Our advice: record the date on which you last read the known-issues page in every analysis log.
The page is maintained after the release, and an entry published later can change a sample
without any change in the archive tables.
:::

## Open questions

- The quasar and galaxy parallax bias has no published correction. Whether it depends on host
  flux in a way that a user could model from the morphology columns is not stated.
- The ESA page does not say which "combined model" is missing from the `non_single_star` bits.

## Sources

- Gaia DR4 known issues: <https://www.cosmos.esa.int/web/gaia/dr4-known-issues> (read 2026-12-02).
- `gaia_crf4` data model:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/>.
