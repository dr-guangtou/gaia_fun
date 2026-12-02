# Mints et al. 2026: crowded-field image analysis

| Item | Value |
| --- | --- |
| Citation | Mints, A., Weingrill, K., Castañeda, J., Hernández, J., De Angeli, F., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Crowded-field image analysis |
| DOI | [10.1051/0004-6361/202663576](https://doi.org/10.1051/0004-6361/202663576) |
| Local copy | `aa63576-26.pdf`, 20 pages, manuscript dated 2026-11-30 |
| Bibliography key | `mints2026_crowded_fields` |
| Topics | Crowded fields, Sky Mapper images, SIF images, globular clusters, Magellanic Clouds |
| Used on | [Crowded fields](../../core/crowded_fields.md), [Local Group](../../extragalactic/local_group.md), [Star clusters](../../extragalactic/star_clusters.md) |

## What the paper delivers

Gaia's readout-window strategy fails above a source density of 1 050 000 objects per square degree (Sect. 1, p. 1). For nine regions Gaia also recorded full two-dimensional Sky Mapper (SM) images in Service Interface Function (SIF) mode. A dedicated crowded-field (CF) pipeline turns more than 13 000 of these images into astrometry and G photometry for 19 719 087 sources, of which 6 992 553 are not in the nominal data (abstract, p. 1; Sect. 2, p. 1). CF sources are less precise than nominal ones and have no colour information. In the dense centres the catalogue is deeper and denser; the abstract says by three magnitudes and a factor of 10 in density (abstract, p. 1).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `crowded_field_source` | Astrometry and G photometry for all CF sources, 19 719 087 rows | Sect. 5.1, p. 11; Table 2, p. 12 |
| `crowded_field_coverage_map` | HEALPix level-12 cells (about 1 arcmin) with the number of covering images, 67 851 rows | Sect. 5.2, p. 11 |
| `crowded_field_image_summary` | Searchable metadata of the images, 12 314 rows | Sect. 5.3, p. 11-12 |
| `crowded_field_image` | Calibrated SIF images as FITS with WCS, DataLink product of the summary table, 12 314 files | Sect. 5.4, p. 12 |
| `crowded_field_epoch_astrometry` | One position per observation, DataLink product of `crowded_field_source`, 662 551 394 rows, with `image_id` | Sect. 5.5, p. 12 |
| `crowded_field_epoch_photometry` | One calibrated G magnitude per observation, 662 551 394 rows, no `image_id` | Sect. 5.6, p. 13 |
| `CrowdedFieldMOCMap` | IVOA multi-order coverage maps, nine FITS files on the auxiliary data page | Sect. 5.7, p. 13 |
| `all_source_match`, `crowded_field_source_environment_match` | Matches of CF sources to nominal and SEAPipe sources within 120 mas | Sect. 5.8, p. 13-14 |

The nine regions (Table 1, p. 2; sources in parentheses) are Baade's Window (5 433 682), the LMC (4 523 136), 47 Tuc (332 016), NGC 4372 (140 798), omega Cen (857 693), M4 (107 093), M22 (948 562), Sagittarius I (5 823 379) and the SMC (1 552 728). The total area is 12.3 deg²; 13 421 images were observed and 12 314 processed. M31 and M33 are not among them (Table 1, p. 2).

Column names quoted in the paper: `source_id`, `ref_epoch`, `ra`, `ra_error`, `dec`, `dec_error`, `pmra`, `pmra_error`, `pmdec`, `pmdec_error`, `phot_g_mean_mag`, `l`, `b`, `n_scans`, `matched_transits`, `is_spurious`, `astrometric_duplicate_source_id`, `matched`, `has_epoch_photometry`, and `winning_source_id_astro` in `gaia_source` (Sect. 3.3-3.7, p. 3-5; App. B, E).

Effect on the main catalogue (Sect. 3.7, p. 5-6; Table 3, p. 13): 6 992 553 new CF sources were added to `gaia_source`, filled only from `crowded_field_source`. For 3 193 725 nominal sources the astrometry was replaced by CF astrometry; their `source_id` is unchanged and the CF source is named in `winning_source_id_astro`. Nominal photometry is never replaced. More than 10 million `gaia_source` rows therefore carry CF astrometry (Sect. 5.8, p. 13). More than 13 million CF sources have a nominal match (Sect. 3.7, p. 5).

## Method

- **Detection.** Bias and dark subtraction and background estimation, then iterative PSF fitting from the brightest to the faintest source, four fit cycles per detection round and three rounds, each using the scene of previously fitted sources (Sect. 3.1, p. 3).
- **New in DR4 versus the Focused Product Release.** A far-PSF model, a PSF reliability mask reducing the nominal PSF window to nine along-scan samples, four instead of two fit iterations, removal of detections within two samples of the image border, masks for PSF spikes and cosmic-ray tails, a filter removing about 5.6 million spurious bright detections, 32 images with strong stray light cut (80 more weakly affected were kept), and removal of everything within 20 arcsec of gamma Sgr ($G=2.72$) (Sect. 3.1, p. 3). About 6.2 million of 848 million detections were removed (Sect. 3.1, p. 3).
- **Cross-match.** Same software as the FPR with parameters adapted to density. A source needs at least 10 detections and detections in at least 50% of the scans that could have seen it; this reduced almost 60 million sources to just under 20 million, using 78% of all detections (Sect. 3.3, p. 3-4).
- **Astrometry.** An AGIS six-parameter solution (position, PM, parallax, pseudocolour) with the prior $\Delta\nu_{\rm eff}\sim N(0,0.085^2)$ with 0.085 $\mu\mathrm{m}^{-1}$, so the pseudocolour error cannot exceed 0.085 $\mu\mathrm{m}^{-1}$. A new calibration update step lowers the uncertainties slightly and "substantially reduces systematic biases" (Sect. 3.4, p. 4).
- **Photometry.** Overlap calibration against the intermediate nominal AGIS catalogue with a 50 mas matching radius (Sect. 3.5, p. 4).
- **Consolidation.** A 120 mas positional match to nominal and SEAPipe sources; the source with better astrometry wins (Sect. 3.7, p. 5-6).

## Results and validation

- **Why CF is less precise (Sect. 4, p. 5).** The SM CCDs are binned 2 x 2 and the PSF FWHM is about two pixels, so the sampling is poor and the resolution about a factor of two lower. The SM detection noise is 25% above AF1 and a factor of 2.4 above AF2 to AF9. The median nominal source has 7.5 times more detections. There is no colour. The SM excess-noise calibration was not done in AGIS, "which leads to underestimated uncertainties", especially for bright stars.
- **Depth.** For local densities below $10^6$ deg⁻² CF adds few sources and reaches $G=21$. Above $10^7$ deg⁻² in GCs it adds many sources as bright as $G=18$ and is "fairly complete down to $G=20$" against HST catalogues (Sect. 4.1, p. 6-7; Fig. 3-4). Completeness is limited mainly by blending. Only 0.6% of SEAPipe sources brighter than $G=21$ are missing from CF (Sect. 4.1, p. 7).
- **Astrometric precision.** At $12<G<16$ positions and parallaxes reach a few tenths of a milliarcsecond and PMs a few tenths of a mas yr⁻¹ (Sect. 4.2.1, p. 7). CF astrometry is at least six times less accurate than nominal; nominal uncertainties scaled by $2\sqrt{7.5}$ (Fig. 6 caption; the text says a factor of six) match the CF values (Sect. 4.2.1, p. 8-10).
- **Biases.** CF values differ from nominal values by a linear function of G: $V_{\rm nominal}=V_{\rm CF}+aG+b$, with coefficients per region and parameter in Table C.1 (p. 17). For the LMC, parallax $a=-0.072\pm0.001$ and $b=0.634\pm0.020$; for the SMC, $a=-0.069\pm0.002$ and $b=0.696\pm0.029$. Some regions retain spatial bias variations of about 0.2 mas in positions and parallaxes and 0.15 mas yr⁻¹ in PMs (Sect. 4.2.2, p. 9; App. C, p. 17).
- **Uncertainty reliability.** The standard deviation of the normalised CF-minus-nominal differences is 1.0 to 1.1 in all regions and quantities, so the published uncertainties are judged reliable except for the bright-star caveat above (Sect. 4.2.3, p. 9-10).
- **Photometry and epoch data.** Scaled to 50 observations per source the CF median uncertainty meets the nominal one in the fainter half of the magnitude range; new sources in the densest areas remain well below nominal precision (Sect. 4.3, p. 10-11). The best epoch accuracy, for a single observation at $G<12$, is 0.1 mas and about 1 mmag (Sect. 4.4, p. 11). Epoch data cover up to 70 measurements per source over up to 5.5 years (Sect. 6, p. 14).
- **Crowding examples.** Fig. 5 (p. 8) compares a SIF image of Sagittarius I with a Euclid Q2 image. The CF catalogue dominates the dense area, and Euclid confirms that sources hard to see by eye are real (Sect. 4.1, p. 8).

## Caveats and usage advice

The recommended query for reliable CF sources (Appendix E, p. 17), here for 0.8 deg around the omega Cen centre:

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

The last two clauses remove duplicates and spurious sources (Appendix E, p. 17).

- There is no BP/RP photometry and no XP spectrum. "We strongly discourage" using the pseudocolour as a colour proxy (Sect. 5.1, p. 11).
- The table may still contain spurious sources (Sect. 5.1, p. 11). Fewer than 250 000 are flagged `is_spurious` (Sect. 3.4, p. 4). Cross-match parameters tuned for density lose some high-proper-motion stars (Sect. 3.3, p. 3).
- The coverage maps are only a first estimate; the true number of scans is `n_scans` per source (Sect. 4.5, p. 11).
- Sources near region edges with just over 10 detections can have positional errors above 100 mas, so some true matches to nominal sources are missed; two-parameter CF solutions with errors above 100 mas should be used with care (App. B.2, p. 17).
- Because of the nominal-catalogue quality criteria, about 110 000 CF sources are missing from `gaia_source` although they are in `crowded_field_source` (Sect. 5.8, p. 13-14). About 88 000 duplicate pairs of a SEAPipe source and a CF source exist in `gaia_source` (Sect. 3.7, p. 6).
- The CF bias correction aligns CF to nominal astrometry but is not the nominal parallax bias of Lindegren et al. 2026, which was derived for AF CCDs; apply both corrections in the correct order (App. C, p. 17).
- Known issues (Appendix B, p. 16-17): 483 sources brighter than $G=16$ in `gaia_source` are missing from CF, including gamma Sgr and ten further stars with $G<7.2$ listed in Table B.1 (the long exposures saturate them and degrade the scene around them); a matching bug offset nominal positions by the parallax for about 3000 CF sources in `all_source_match`; about 40 000 CF sources have implausibly negative predicted across-scan positions (between -13 000 and -600 mas) without apparent loss of accuracy; and `has_epoch_photometry` is wrongly false for all CF sources although epoch photometry exists. The official known-issues page lists the last item too.

## Extragalactic relevance

The CF regions include the LMC (2.22 deg², 4 523 136 sources) and the SMC (1.6 deg², 1 552 728 sources) and five Galactic GCs (47 Tuc, NGC 4372, omega Cen, M4, M22), plus two bulge windows (Table 1, p. 2). The paper treats no M31, M33, extragalactic globular clusters or ultra-compact dwarfs, and does not discuss quasars, galaxies, IPD parameters, RUWE, astrometric excess noise or BP/RP flux excess. Its HST validation uses LMC and SMC cluster catalogues (Sect. 4.1, p. 7). The sibling Local Group paper shows the effect in the LMC bar: 50 103 CF sources added to 40 175 nominal ones in one SIF image region (aa62982, Sect. 5, p. 15). Our inference: for dense Local Group cores and Galactic GCs, the depth-versus-density relation (Fig. 3-4) and the underestimated bright-star errors are the main points for users; the FITS images with WCS would allow independent PSF photometry of compact systems inside the nine regions (Sect. 5.4, p. 12).

## Where to look in the paper

- Table 1 (p. 2): regions. Table 2 (p. 12): products. Table 3 (p. 13): CF sources in other tables. Table B.1 (p. 17): missing bright stars. Table C.1 (p. 17): bias coefficients.
- Fig. 2 (p. 5): density profiles in the five GCs. Fig. 3-4 (p. 6-7): depth versus density against nominal and HST.
- Fig. 5 (p. 8): CF versus Euclid Q2. Fig. 6 (p. 8): uncertainties versus G. Fig. 7-8 (p. 8-9): the X-shaped PM distribution of omega Cen and its correlations; Fig. D.1 (p. 19) for the other regions.
- Fig. 12-13 (p. 10-11): photometric and epoch uncertainties. Fig. 14 (p. 12): LMC coverage map.

## Errata and open questions

- The abstract claims a three-magnitude gain in depth, while the conclusion says about two magnitudes (abstract, p. 1; Sect. 6, p. 14).
- The Fig. 6 caption scales the nominal uncertainties by $2\sqrt{7.5}$, whereas Sect. 4.2.1 (p. 9) says a factor of six.
- The paper lists only the main columns of `crowded_field_source`; the full list is in the DR4 documentation, chapter 9 (Mints et al. 2026), which also holds the list of 32 stray-light images.
- Gaia Collaboration, Brown & Vallenari 2026 (the DR4 summary paper) and several 2026 companion papers are cited as in preparation or submitted.
