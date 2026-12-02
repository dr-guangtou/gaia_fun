# Crowded fields

What is the crowded-field (CF) processing, which regions does it cover, what does `crowded_field_source` contain, and how good is it? This page is for researchers working in dense stellar fields (globular cluster cores, the Galactic bulge, the Magellanic Clouds) who need to know when the DR4 source list is complete, where the extra sources come from, and which flags to apply.

## In short

- Gaia's nominal readout fails above about 1 050 000 objects per square degree; for nine regions Gaia also recorded full two-dimensional Sky Mapper (SM) images, processed by a dedicated pipeline ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 1, p. 1; Sect. 2, p. 1).
- The table `crowded_field_source` has 19 719 087 sources over 12.3 square degrees; 6 992 553 are new relative to the nominal catalogue and were added to `gaia_source` (Sect. 3.7, p. 5-6; Table 1, p. 2) ([DR4 data products](https://www.cosmos.esa.int/web/gaia/dr4)).
- For another 3 193 725 nominal sources the astrometry in `gaia_source` was replaced by CF astrometry; photometry is never replaced (Sect. 3.7, p. 5; Table 3, p. 13).
- CF sources are G-band only with no meaningful colour, and are at least six times less accurate in astrometry than nominal ones (Sect. 4.2.1, p. 10; Sect. 5.1, p. 11).
- The published CF uncertainties are reliable within about 10% (normalised residuals of 1.0 to 1.1), except that bright stars are underestimated because the SM excess-noise calibration was not done (Sect. 4, p. 5; Sect. 4.2.3, p. 9-10).
- Use `is_spurious = 'False'` and `astrometric_duplicate_source_id is null` (App. E, p. 17).
- A known issue: `has_epoch_photometry` is false for every CF source although epoch photometry exists ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues); Mints et al. 2026, App. B.5, p. 17).

## What the processing is

Gaia normally reads out small windows around each detected source; in very dense sky the windows overload and faint sources are lost. In Service Interface Function (SIF) mode the whole SM CCD is read out, giving images 983 samples wide and up to 32 768 samples long, binned 2 by 2 on board ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 2, p. 1). More than 13 000 such images were taken, 12 314 of them processed; the rest fell in gaps without attitude data (Sect. 2, p. 1-2; Table 1, p. 2). The pipeline is a variant of the nominal one: detection and image-parameter determination by iterative PSF fitting, a cross-match that groups detections, an AGIS astrometric solution, and an overlap photometric calibration to the nominal system (Sect. 3, p. 2-4). A Focused Product Release in 2023 published about half a million sources in the omega Cen region; DR4 covers all nine regions (Sect. 1, p. 1).

## Regions and counts

| Region | Area (deg$^2$) | Images processed | Sources |
| --- | --- | --- | --- |
| Baade's Window (bulge) | 1 | 850 | 5 433 682 |
| Large Magellanic Cloud | 2.22 | 2043 | 4 523 136 |
| 47 Tuc (NGC 104) | 1.72 | 2089 | 332 016 |
| NGC 4372 | 1.13 | 1135 | 140 798 |
| Omega Centauri (NGC 5139) | 1.83 | 2122 | 857 693 |
| M 4 (NGC 6121) | 0.95 | 537 | 107 093 |
| M 22 (NGC 6656) | 0.75 | 649 | 948 562 |
| Sagittarius I (bulge) | 1.1 | 997 | 5 823 379 |
| Small Magellanic Cloud | 1.6 | 1892 | 1 552 728 |
| Total | 12.3 | 12 314 | 19 719 087 |

Source: Table 1 (p. 2) of [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md). There are 848 427 426 detections, of which 662 551 394 were used to build sources (Table 1, p. 2). M31, M33 and other galaxies are not covered.

## What the products are

| Table | Content | Rows | Source |
| --- | --- | --- | --- |
| `crowded_field_source` | Astrometry and G photometry | 19 719 087 | Sect. 5.1, p. 11 |
| `crowded_field_coverage_map` | HEALPix level-12 cells (about 1 arcmin) with number of covering images | 67 851 | Sect. 5.2, p. 11 |
| `crowded_field_image_summary` | Searchable image metadata | 12 314 | Sect. 5.3, p. 11-12 |
| `crowded_field_image` | Calibrated FITS images with WCS; DataLink product | 12 314 | Sect. 5.4, p. 12 |
| `crowded_field_epoch_astrometry` | Positions per observation, with `image_id`; DataLink product | 662 551 394 | Sect. 5.5, p. 12 |
| `crowded_field_epoch_photometry` | G magnitude per observation, no `image_id`; DataLink product | 662 551 394 | Sect. 5.6, p. 13 |
| `CrowdedFieldMOCMap` | IVOA multi-order coverage maps, one per region (FITS, auxiliary data) | 9 | Sect. 5.7, p. 13 |
| `all_source_match`, `crowded_field_source_environment_match` | Matches of CF to nominal and SEAPipe sources within 120 mas | 12 295 365 and 2 297 322 | Sect. 5.8, p. 13 |

Source: [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md); the row count of `crowded_field_source` also appears on the [DR4 page](https://www.cosmos.esa.int/web/gaia/dr4). Each FITS image has three extensions: the calibrated image with WCS header, a table of bright sources and a grid of background levels; images are not rebinned (Sect. 5.4, p. 12). Epoch data hold up to 70 measurements per source over up to 5.5 years (Sect. 6, p. 14).

Columns named in the paper (Sects. 3.3-3.7, 5.8, App. B and E): `source_id`, `ref_epoch`, `ra`, `ra_error`, `dec`, `dec_error`, `pmra`, `pmra_error`, `pmdec`, `pmdec_error`, `phot_g_mean_mag`, `l`, `b`, `n_scans` (scans in which the source could have been seen), `matched_transits` (detections), `is_spurious`, `astrometric_duplicate_source_id`, `matched` (true if a nominal match exists) and `has_epoch_photometry`. In `gaia_source`, `winning_source_id_astro` names the CF source that supplied the astrometry. The paper does not list all columns; see the [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/).

## How CF sources enter `gaia_source`

A CF source is matched to nominal sources within 120 mas ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 3.7, p. 5). More than 13 million CF sources have a nominal match; unmatched, non-spurious ones are "new" and enter `gaia_source` with their own CF `source_id`. Where the CF astrometry is better, it replaces the nominal astrometry but the nominal `source_id` stays (Sect. 3.7, p. 5-6). Counts in the other tables are in Table 3 (p. 13): 6 992 553 new sources, 3 193 725 nominal sources with superseded astrometry, and 1 171 334 CF-SEAPipe matches in which the CF source wins. More than 10 million `gaia_source` rows therefore carry CF astrometry (Sect. 5.8, p. 13). See [Astrometry](astrometry.md) for the `astrometry_origin` provenance.

## How good it is

- **Depth.** Below $10^6$ sources per square degree the CF list adds few sources, down to $G=21$. Above $10^7$ per square degree in globular clusters it adds many sources as bright as $G=18$ and is "fairly complete down to $G=20$" against HST catalogues (Sect. 4.1, p. 6-7; Figs. 3-4). The limit is blending, not density. Only 0.6% of SEAPipe sources brighter than $G=21$ are missing from CF (Sect. 4.1, p. 7).
- **Astrometry.** At $12<G<16$ the position and parallax errors are a few tenths of a milliarcsecond and the proper-motion errors a few tenths of a mas yr$^{-1}$ (Sect. 4.2.1, p. 7). CF is "at least six times less accurate" than nominal data (Sect. 4.2.1, p. 10).
- **Why it is worse.** The 2 by 2 binning and PSF FWHM of about two pixels give a factor of about two lower resolution; SM detection noise is 25% above AF1 and 2.4 times above AF2-AF9; the median nominal source has 7.5 times more detections; there is no colour; blending is heavy (Sect. 4, p. 5).
- **Photometry.** Scaled to 50 observations per source, the CF median uncertainty meets nominal precision only in the fainter half of the magnitude range; new sources in the densest areas stay well below nominal precision (Sect. 4.3, p. 10-11). Best epoch accuracy for one observation at $G<12$ is 0.1 mas and about 1 mmag (Sect. 4.4, p. 11).
- **Bias to nominal.** CF values differ from nominal ones by a linear function of $G$, $V_{\rm nominal}=V_{\rm CF}+aG+b$, with coefficients per region in Table C.1 (p. 17). For the LMC parallax $a=-0.072\pm0.001$, $b=0.634\pm0.020$; for the SMC $a=-0.069\pm0.002$, $b=0.696\pm0.029$. Residual spatial bias variations reach about 0.2 mas (positions, parallaxes) and 0.15 mas yr$^{-1}$ (proper motions) in some regions (Sect. 4.2.2, p. 9; App. C, p. 17).
- **Uncertainties.** The standard deviation of normalised CF-minus-nominal differences is 1.0 to 1.1 for all quantities and regions (Sect. 4.2.3, p. 9-10).

Source for this section: [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md).

## Caveats

:::{warning}
Bright-star uncertainties are underestimated: the SM excess-noise calibration "was not performed in AGIS". Do not use the pseudocolour as a colour proxy; there is no BP/RP photometry or XP spectrum for CF sources ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 4, p. 5; Sect. 5.1, p. 11).
:::

- The table "might still contain spurious sources" and duplicates; fewer than 250 000 are flagged `is_spurious` (Sect. 3.4, p. 4; Sect. 5.1, p. 11). About 88 000 duplicate pairs of a CF and a SEAPipe source are both in `gaia_source` (Sect. 3.7, p. 6).
- Some high-proper-motion stars are missed because of the cross-match tuning, and the coverage maps are a first estimate only; use `n_scans` per source (Sect. 3.3, p. 3; Sect. 4.5, p. 11).
- Sources near region edges with just over 10 detections can have position errors above 100 mas, so true nominal matches are missed; use two-parameter CF solutions with errors above 100 mas "with care" (App. B.2, p. 17).
- About 110 000 CF sources are missing from `gaia_source` because their only nominal matches failed its quality criteria (Sect. 5.8, p. 13-14).
- The CF pipeline masks stray-light features: 32 images were cut and 80 more are weakly affected (Sect. 3.1, p. 3). Everything within 20 arcsec of gamma Sgr was removed (Sect. 3.1, p. 3).
- Known bugs (App. B, p. 16-17): 483 sources brighter than $G=16$ in `gaia_source` are missing from CF (including gamma Sgr and ten stars with $G<7.2$ listed in Table B.1); about 3000 CF sources have wrong matches in `all_source_match`; about 40 000 have an implausibly negative predicted across-scan position (without apparent loss of accuracy); and `has_epoch_photometry` is wrongly false for all CF sources ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- CF astrometry follows the SM calibration, so the nominal parallax bias of [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), derived for AF CCDs, does not strictly apply; the paper says to apply the CF correction and the nominal correction "in the correct order" (App. C, p. 17 of Mints et al.). See [Parallax zero point](parallax_zero_point.md).
- The `ruwe` column is null for CF astrometry origins ([DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)); the paper describes no IPD, excess-noise or BP/RP excess diagnostics for CF sources.

## Recommended practice

The paper's query for all reliable CF sources within 0.8 deg of the omega Cen centre (App. E, p. 17 of [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md)); the last two clauses remove duplicates and spurious sources:

```sql
SELECT source_id, ref_epoch, ra, ra_error, dec,
dec_error, pmra, pmra_error, pmdec, pmdec_error,
phot_g_mean_mag, l, b, n_scans
FROM gaiadr4.crowded_field_source
WHERE
1=CONTAINS(POINT('ICRS', ra, dec),
CIRCLE('ICRS',
201.69399972775088, -47.484610741298994, 0.8))
AND astrometric_duplicate_source_id is null
AND is_spurious = 'False'
```

:::{tip}
Our suggestion: to find which `gaia_source` rows carry CF astrometry, test `winning_source_id_astro` and `astrometry_origin`; to avoid double counting between `gaia_source` and `crowded_field_source`, work from one table and use `all_source_match` to link the two. Check `n_scans` and `matched_transits` before trusting a faint source near a region edge, and apply the linear bias correction of Table C.1 only when mixing CF and nominal astrometry in one sample.
:::

:::{note}
Our inference: for a marginally resolved or compact object inside one of the nine regions, the FITS images with WCS and bright-source tables (Sect. 5.4, p. 12) allow independent PSF photometry, but the paper offers no guidance on extended sources.
:::

## Extragalactic relevance

The LMC and SMC are two of the nine regions. In one SIF region of the LMC bar, `crowded_field_source` adds 50 103 sources to the 40 175 from standard processing ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 5, p. 15); see [Local Group](../extragalactic/local_group.md). Five regions are Galactic globular clusters; see [Star clusters](../extragalactic/star_clusters.md). The paper does not discuss quasars, galaxies or extended sources in CF images.

## Open questions

- The paper lists only the main columns of `crowded_field_source`; the full list is in the DR4 documentation (chapter 9 of the DR4 documentation).
- The abstract states a depth gain of three magnitudes and a density gain of a factor 10 in the centres, the conclusion about two magnitudes (abstract, p. 1; Sect. 6, p. 14).
- The Fig. 6 caption scales nominal uncertainties by $2\sqrt{7.5}$, the text says a factor of six (Sect. 4.2.1, p. 9).
- No IPD or excess-noise diagnostics for CF sources are described; check the data model for the columns present.

## Sources

- [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md): the crowded-field paper.
- [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md) and [Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md): use of the CF data in the LMC bar and in globular clusters.
- [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md): nominal parallax bias.
- [DR4 data products](https://www.cosmos.esa.int/web/gaia/dr4), [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues), [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/), [DR4 documentation](https://gea.esac.esa.int/archive/documentation/GDR4/).
