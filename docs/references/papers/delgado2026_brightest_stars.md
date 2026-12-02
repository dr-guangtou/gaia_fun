# Delgado et al. 2026: astrometry of the brightest stars from non-nominal observations

| Item | Value |
| --- | --- |
| Citation | Delgado, A., Martín-Fleitas, J., Prusti, T., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Astrometry of the brightest stars from non-nominal observations |
| DOI | [10.1051/0004-6361/202662818](https://doi.org/10.1051/0004-6361/202662818) |
| Local copy | `aa62818-26.pdf`, 17 pages (manuscript dated 17 November 2026) |
| Bibliography key | `delgado2026_brightest_stars` |
| Topics | Very bright stars, virtual-object synchronised observations, bright-source astrometry |
| Used on | [Astrometry](../../core/astrometry.md) |

## What the paper delivers

Gaia was not designed to observe stars brighter than G < 6. On-board configuration changes extended the nominal bright limit to G of about 2 to 3, and a dedicated mode, "VO sync", was added for the very brightest stars (abstract, p. 1; Sect. 1, p. 2). VO sync observations are forced acquisitions of observation windows timed to coincide with the focal-plane transit of very bright stars with G ≤ 1.75. They are combined into mosaics, cropped to nominal window size and processed with the standard astrometric software (abstract, p. 1).

DR4 gives astrometric parameters for 49 very bright stars, with positional uncertainties below 5 mas for 30 of them, and releases their epoch astrometry. Hipparcos is still formally more precise for many sources, and most VO sync data were taken after the DR4 time interval, so DR5 should supersede these results (abstract, p. 1; Sect. 10, p. 12).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `bright_source_astrometry` | Astrometric solutions of the VO sync stars, with the field `matched_source_id` linking to the nominal core solution | Sect. 6.3, p. 8; Sect. 7.2, p. 9; Sect. 10, p. 12 |
| `bright_source_epoch_astrometry` (DataLink) | Epoch astrometry for 49 stars, using the same configuration as the core epoch astrometry | Sect. 6.4, p. 8 |
| Table A.1 of the paper | Names, Hipparcos identifiers, spectral types, G, `source_id` and solution type of all VO sync stars | Sect. 5, p. 6; Appendix A, p. 14–15 |

- The `source_id` values of these stars are not in `gaia_source` or `all_source_astrometry` (Sect. 5, p. 6).
- The VO sync dataset has 700 images of stars with G ≤ 1.75, of which 505 are good quality, meaning three or four diffraction spikes in the window (Sect. 5, p. 6). The stars were targeted from a list of 50. The pipeline found 51 in the cross-match, and the epoch astrometry covers 49 stars (Sect. 5.1, p. 6).
- 20 of the 49 stars have six-parameter solutions (position, parallax, proper motion, pseudocolour) and 29 have two-parameter, position-only solutions. The six-parameter stars have parallax uncertainties below 1.5 mas, except $\lambda$ Vel with about 7.7 mas. Of the 29 two-parameter stars, 10 have positional uncertainties below 5 mas (Sect. 6.3, p. 7–8).
- The reference epoch is J2017.5 (TCB), as in the core solution, although J2019.15 would suit the data best (Sect. 6.2, p. 7).
- Data span: operational VO sync started at revolution 6005 on 8 December 2017, and the DR4 period ends at revolution 9100.287 on 20 January 2020 (Sect. 5.2, p. 6).

## Method

- **Virtual objects.** The virtual-object algorithm can inject up to 4095 detections into the on-board processing chain. VO sync uses the 155 spare objects per processing unit, giving 105 mosaics across the seven units (Sect. 3.1, p. 2–3; Sect. 3.3, p. 4–5).
- **Mosaic.** Ten class_0 windows (five along scan, two across scan) of 18 × 12 pixels cover 90 × 24 pixels in the astrometric field, about 5.30 × 4.24 arcsec (Sect. 3.2.5, p. 4). The windows follow an "ABBAA" pattern of class_0a and class_0b objects to avoid saturating on-board resources in the photometers (Sect. 3.2.6, p. 4). Transit predictions come from the Gaia observation scheduling tool with per-field corrections, which gives a success rate above 93% with two across-scan windows (Sect. 3.2.1, p. 3). Each mosaic is observed about 720 times per two-month upload, but only one observation coincides with the star, a duty cycle of about 0.14% (Sect. 3.3, p. 4–5).
- **Pipeline.** The VO sync mosaics are filtered, cross-matched to a catalogue of very bright stars, classified by saturation (threshold 55 000 ADU), number of diffraction spikes and centroid position, and cropped to standard windows (Sect. 4, p. 5).
- **Astrometry.** The image parameters come from the intermediate data update with the nominal line and point spread function calibrations. The astrometry is the secondary-solution mode of AGIS, with starting values from Hipparcos and radial velocities from SIMBAD (Sect. 6.1–6.2, p. 7). Six-parameter solutions require `visibility_periods_used` of at least 8 and `astrometric_sigma5d_max` below 50 (as in Hernández et al. 2026) (Sect. 6.3, p. 7). The default colour $\nu_{\rm eff}$ is used and the pseudocolour is fitted. G magnitudes were derived from Hipparcos photometry with the Riello et al. (2021) transformations because AGIS picks the calibration by G (Sect. 6.2, p. 7; Appendix B, p. 14).

## Results and validation

- A comparison with the 2.8 billion core-solution sources, with a 1 arcsec matching radius, gives 24 matches. A cut of ±0.1 mag between Hipparcos-derived and Gaia G leaves 20 reliable matches, with a maximum separation of 503 mas before the cut. They fall into four groups: core six-parameter with VO sync six-parameter (4 stars, separations below 5 mas, good agreement), core six-parameter with VO sync two-parameter (2), core two-parameter with `quality_flag = 0` (4) and core two-parameter with `quality_flag` different from 0 (14 before the magnitude cut) (Sect. 7.2, p. 9).
- For the four stars with both solutions, the VO sync parallax is formally better for $\beta$ Car, $\beta$ UMi and $\gamma$ Dra, and the core parallax for $\epsilon$ UMa (Sect. 7.2, p. 9–10).
- Positional uncertainty is 1 mas or better for five stars ($\epsilon$ CMa, $\delta$ CMa, $\beta$ UMi, $\alpha$ TrA, $\gamma$ Dra), and another 11 are below 2 mas (Sect. 8, p. 10).
- Propagated to J2017.5, the VO sync positions are formally more precise than the Hipparcos re-reduction in 31 cases and than the USNO Bright Star Catalog in 23 cases. At J2030.0, 16 of the six-parameter stars beat Hipparcos and 8 beat the propagated Bright Star Catalog (Sect. 8, p. 10–11).
- Separations from Hipparcos and from the Bright Star Catalog exceed the formal uncertainties, probably because of multiplicity and non-linear motion (Sect. 8, p. 10–11).
- For parallax and proper motion, Hipparcos is formally better except for $\beta$ Cru and $\delta$ CMa (and $\delta$ CMa in declination proper motion). Eleven parallaxes are more precise than the Bright Star Catalog (Sect. 8, p. 11).
- Completeness: of the 230 brightest stars, 39 are absent from both `gaia_source` and `all_source_astrometry`. 37 of them are VO sync stars. The other two, $\alpha$ Cen A and B, lacked acceptable observations (Sect. 9, p. 12).

## Caveats and usage advice

- The pipeline cannot separate two stars in one mosaic. All transits attributed to $\alpha$ Cru B are in fact $\alpha$ Cru A, and the companion $\alpha$ UMa B is detected but not processed (Sect. 7.1, p. 8–9). Combining the epoch astrometry as described in the paper improves $\alpha$ Cru A (Sect. 6.4, p. 8).
- $\alpha$ Cen A and B have no acceptable observations. $\alpha$ CMa and $\alpha$ Vir were observed only 3 and 4 times (Sect. 5.1, p. 6).
- The images are highly saturated, with a median of 32 samples above the 55 000 ADU threshold and up to 150 (Sect. 5.3, p. 6). The authors say the point spread function bias is probably dominated by saturation, and no blooming calibration exists yet (Sect. 6.2, p. 7; Sect. 10, p. 12).
- Proper motions of bright stars are often affected by orbital motion. The paper makes no general recommendation on which catalogue's proper motion to prefer and advises using the most recent catalogue for the epoch of interest, with caution for multiples (Sect. 8, p. 11).
- Epoch propagation between catalogues should use the epoch-propagation functions of the Gaia archive with full covariances (Sect. 8, p. 10).
- The epoch astrometry can be refit with the `gaia-supdate` package, for example for the five stars with two-parameter solutions (Sect. 6.4, p. 8).
- The Sky Mapper images of the 230 brightest stars are not in DR4 (Sect. 1, p. 2).

## Extragalactic relevance

None stated in the paper. Our inference: the stars are all Galactic, so the relevance is only that bright-star astrometry is separate from `gaia_source`.

## Where to look in the paper

- Fig. 1–2 (p. 3–4): the VO sync mosaic and transit prediction residuals.
- Fig. 3 (p. 5) and Fig. 6 (p. 7): example mosaic and levels of saturation.
- Table 2 and Fig. 5 (p. 6): time coverage and transits versus time.
- Fig. 8 (p. 8): visibility periods versus `astrometric_sigma5d_max` for six-parameter and two-parameter solutions.
- Fig. 9–10 (p. 9): $\alpha$ Cru and $\alpha$ UMa mosaics with companions.
- Fig. 11–12 (p. 10): comparison with the core solution and magnitude consistency.
- Fig. 13–14 (p. 11): comparison with Hipparcos and the Bright Star Catalog.
- Table A.1 (p. 14–15) and Table C.1 (p. 17): the star list and matched core `source_id` values.

## Errata and open questions

- The text states 20 stars with six-parameter solutions (Sect. 6.3, p. 7–8) but later refers to "the 21 sources with 6p solutions" when propagating to J2030.0 (Sect. 8, p. 11). The reason is not given.
- The paper says the Hernández et al. 2026 solution requires more than eight visibility periods (Sect. 6.4, p. 8) but sets the criterion as at least 8 (Sect. 6.3, p. 7).
- The exact fields of `bright_source_astrometry` are not listed in the paper; check the DR4 data model.
