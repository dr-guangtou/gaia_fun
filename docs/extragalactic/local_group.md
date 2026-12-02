# Local Group galaxies

What does DR4 offer for the Magellanic Clouds, M31, M33 and other Local Group galaxies, and how do I select members and use their astrometry? This page is for researchers who want to build a member sample of a nearby galaxy from `gaia_source`, measure its internal or systemic motion, and judge how far the proper motions and parallaxes can be trusted at these distances.

## In short

- DR4 provides a ready-made membership classification for the LMC, SMC, M31 and M33 in two archive tables, `lmc_smc_members` and `m31_m33_members`, with classifier score $S$ and dedicated GSP-Phot parameters ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 7, p. 17). Both are performance-verification tables, and the known-issues page lists incorrect and missing values in `lmc_smc_members` ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The clean samples hold 14 013 185 (LMC), 2 356 728 (SMC), 52 190 (M31) and 28 236 (M33) stars at $S>0.01$ ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 2.2, p. 3-4).
- DR4 recovers the M31 bulge, suppresses the scanning-law sawtooth in parallax and proper motion, and raises the number of LMC stars with line-of-sight velocity from about 31 thousand to about 210 thousand ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 3, p. 6-7).
- M31 and M33 stars lie "very close to the astrometric precision limit"; rotation is detected only by stacking, with systemic proper motions of $(19,-68)$ and $(67,9)\,\mu$as yr$^{-1}$ ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 4.3, p. 11-13).
- Quasar proper-motion zero-point fluctuations across the M31 field fall by a factor of about 3 relative to DR3, but the M31 systemic motion still depends on stellar colour and disagrees with an independent DR3 study ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 4.3, p. 12-13).
- Nine crowded regions, including the LMC bar and the SMC, have extra sources from full Sky Mapper images; they are deeper but have larger proper-motion errors ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 4.2, p. 7-10).
- The `vari_cepheid` table has 4965 Cepheids in the LMC, 4817 in the SMC, 685 in M31, 362 in M33 and 59 in NGC 6822 ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 4.3, p. 9 and 11).
- Standard GSP-Phot parameters and GSP-Spec metallicities are unreliable for these galaxies; use the dedicated GSP-Phot reprocessing and avoid GSP-Spec [M/H] ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 6.1, p. 15-17).

## What is in the release

### Member tables and base samples

| Item | Content | Source |
| --- | --- | --- |
| `lmc_smc_members` | Membership results with probabilities, in-plane coordinates and velocities from each galaxy's geometry, dedicated GSP-Phot parameters | Sect. 7, p. 17 |
| `m31_m33_members` | Membership results, astrometry, dedicated GSP-Phot parameters | Sect. 7, p. 17 |
| `gaia_source` | Source of all base samples; carries `tentative_parallax_bias` | Sect. 2.1, p. 3; Sect. 3, p. 6 |
| `gaia_crf4` | Quasars used to map proper-motion zero-points | Sect. 4.3, p. 11 |

The page numbers above are those of [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md). Neither member table duplicates columns already in `gaia_source` or the standard GSP-Phot table `ap_xp`. The paper does not name the columns of the member tables, so check the [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/).

| Galaxy | Cone and magnitude cut | Base sample | Clean sample ($S>0.01$) | With line-of-sight velocity |
| --- | --- | --- | --- | --- |
| LMC | 15 deg, $G<20.5$ | 20 005 601 | 14 013 185 | 209 766 |
| SMC | 10 deg, $G<20.5$ | 4 231 915 | 2 356 728 | 31 659 |
| M31 | 2.5 deg | 275 579 (114 657 after elliptical cut) | 52 190 | 33 |
| M33 | 1.5 deg | 67 105 (32 595 after elliptical cut) | 28 236 | 22 |

Counts from [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 2.1-2.2 and Table 2, p. 3-4. The adopted centres are (81.28, -69.78) deg for the LMC, (12.75, -73.12) deg for the SMC, (10.68, 41.27) deg for M31 and (23.46, 30.66) deg for M33, at 49.6, 62.8, 785 and 840 kpc (Table 1, p. 3).

### Other Local Group products

- **Cepheids.** `vari_cepheid` has dedicated sub-regions for the LMC, SMC, M31, M33 and NGC 6822. In the table of [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md) (Sect. 4.3, p. 9 and 11) the counts, flags `OK` plus `UNCERTAIN`, are 4965, 4817, 685, 362 and 59. Only long-period, bright fundamental-mode classical Cepheids reach the Gaia limit in M31, M33 and NGC 6822, and their $G_{BP}$ and $G_{RP}$ photometry is missing or unreliable near $G\sim20$-21 (Sect. 4.1 and 5.3, p. 8-12). See [Variability](../core/variability.md).
- **Crowded-field sources.** The LMC and SMC are two of nine regions with full two-dimensional Sky Mapper images (2.22 and 1.6 deg$^2$, 4 523 136 and 1 552 728 sources). M31 and M33 are not among them ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Table 1, p. 2). See [Crowded fields](../core/crowded_fields.md).
- **Quasars as reference.** The Gaia-CRF4 quasars, table `gaia_crf4`, have zero true proper motion and parallax and define the local zero-point ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 4.3, p. 11).
- **Papers not held locally.** The DR4 papers page lists a paper on the parallax and 3D geometry of the LMC and one on global patterns in the quasar proper motions ([DR4 papers](https://www.cosmos.esa.int/web/gaia/dr4-papers)). They are not in this knowledge base; [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md) points to the LMC paper for a detailed parallax analysis (Sect. 3, p. 7).

## How the members were selected

Base samples come only from `gaia_source`, which prioritises astrometric reliability and homogeneity ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 2.1, p. 3). A neural network then separates the galaxy from the Milky Way foreground.

- **LMC and SMC.** A multilayer perceptron with three hidden layers (6, 3, 2 neurons) takes 11 inputs: positions, parallax and error, proper motions and errors, $G$, $G_{BP}$, $G_{RP}$. It is trained on Gaia Object Generator simulations in `gaia_source_simulation`. The threshold $S>0.01$ is the DR3 "complete" value, now called "clean" (Sect. 2.2.1, p. 2-3).
- **M31 and M33.** No simulations exist. The training set is a polygon in a UMAP embedding of the same observables, with random Milky Way stars as negatives; the network has two hidden layers (64, 32). It runs only on elliptical-cut subsamples: $q=1/2$ and position angle 53 deg for M31, $q=0.5/0.7$ and 65 deg for M33 (Sect. 2.2.2, p. 3).

## How good the selection is

| Quantity | LMC | SMC | M31 | M33 | Source |
| --- | --- | --- | --- | --- | --- |
| Classifier AUC on simulations or training data (ROC) | 0.9997 | 0.9997 | 0.9994 | 0.9998 | Sect. 2.3, p. 4 |
| RR Lyrae completeness | 95.1% | 95.0% | not testable | not testable | Table 3 and Sect. 2.3, p. 4 |
| Milky Way contamination from velocities | about 2% (lower limit) | about 2% (lower limit) | about 15% (upper limit) | about 18% (upper limit) | Sect. 2.3, p. 4-5 |

Source: [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md). The M31 and M33 contamination rests on only 33 and 22 stars with velocity, biased to $G\lesssim17$. The LMC and SMC AUC applies to the simulated test set only, and the paper does not give an SMC value separately ("identically"). The LMC-SMC bridge is not recovered reliably (Sect. 3, p. 6).

## What changed since DR3

- The clean LMC sample grows from about 12.1 to 14.0 million stars, the SMC from about 2.2 to 2.4 million, M31 from 48 361 to 52 190 and M33 from 19 863 to 28 236 ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 3, p. 6-7).
- Line-of-sight velocities rise from about 31 thousand to about 210 thousand (LMC) and from about 4 thousand to about 32 thousand (SMC) (Sect. 3, p. 7).
- Background quasars now stand out near zero proper motion in the LMC and SMC proper-motion plots (Sect. 3, p. 7).
- The typical in-plane velocity uncertainty in the LMC falls from about 70 to about 25 km s$^{-1}$ (Sect. 4.2, p. 9).
- The DR3 sawtooth pattern in parallax is "substantially reduced", and in proper motion "strongly suppressed" (Sect. 3, p. 6-7). DR3 used a uniform parallax correction of $-0.02$ mas; DR4 provides `tentative_parallax_bias` per source (Sect. 3, p. 6).

## Kinematic results

The paper fits a flat rotating disc, $v_\phi(R)=v_0\,[1+(r_0/R)^{\alpha_{RC}}]^{-1/\alpha_{RC}}$, to binned medians ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 4.1, p. 7-8; Table 4, p. 8).

| Galaxy | Systemic proper motion | $i$ (deg) | $\Omega$ (deg) | $v_0$ (km s$^{-1}$) |
| --- | --- | --- | --- | --- |
| LMC | (1.843, 0.347) mas yr$^{-1}$ | 28.5 | 318 | 76 |
| M31 | (19, $-68$) $\mu$as yr$^{-1}$ | 80.0 | 37 | 221 |
| M33 | (67, 9) $\mu$as yr$^{-1}$ | 56.7 | 211 | 108 |

Uncertainties are in Table 4 of the paper; for M31 they are asymmetric, for example $v_0=221^{+210}_{-21}$ km s$^{-1}$ (statistical), strongly correlated with the inclination (Sect. 4.3, p. 12-13). The LMC fit gives an inclination of about 15 deg near 1 kpc rising to about 33 deg outside, and an orientation from about 300 to about 320 deg across the bar, consistent with a warp (Sect. 4.2, p. 10-11). The SMC shows a mostly radial expansion of about 50 $\mu$as yr$^{-1}$ per degree, about 14 km s$^{-1}$ kpc$^{-1}$ (Sect. 4.4, p. 14).

## Caveats

:::{warning}
The M31 and M33 systemic motions depend on the stellar population. The M31 blue and red samples give $(34,-25)$ and $(34,-56)\,\mu$as yr$^{-1}$, and the full-sample value differs from a more recent independent result, especially in declination. The listed systematic errors do not include this effect ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 4.3, p. 13; Sect. 8, p. 18-19).
:::

- **Zero-point maps.** Spatial variations of the proper-motion zero-point "can mimic or cancel the expected disc rotation signal" (Sect. 4.3, p. 11 of the same paper). The paper bins CRF4 quasars in 501 by 501 circular bins of about 2.5 arcmin radius and applies the bin medians as offsets; the exact recipe is not given beyond the Fig. 8 caption (Sect. 4.3, p. 11-12).
- **Parallax systematics on small scales.** [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md) give an RMS parallax systematic of about 2.9 to 3.5 $\mu$as in the LMC on scales of 0.1 to 4.5 deg, and about 8 $\mu$as for quasars above 1 deg (Sect. 7.5, p. 30-31). [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md) find small-scale variations (below about 10 deg) that are not corrected and can exceed 10 $\mu$as for faint sources (abstract, p. 1; Sect. 6.3, p. 16). Their check of the corrected mean parallax of Local Group galaxies shows differences from literature values of $+1.7$ (LMC), $+3.6$ (SMC), $+9.7$ (M31) and $-1.5\,\mu$as (M33) (Table 6, p. 17). See [Parallax zero point](../core/parallax_zero_point.md).
- **Residual structure.** Parallax maps of the LMC and SMC still show structure along the bar, the spiral arm and the inner SMC that "likely reflect residual biases" ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 3, p. 6-7).
- **Crowding.** In the densest regions the classifier "Milky Way" panels show overdensities attributed to blending (Sect. 2.3, p. 3 of the same paper). The Gaia EDR3 velocity dispersions above 100 km s$^{-1}$ in the LMC bar were a crowding artefact; the paper does not assess the underestimated crowded-field proper-motion errors reported earlier (Sect. 4.2, p. 9).
- **Astrophysical parameters.** Standard GSP-Phot converges to foreground dwarf solutions for these stars. Calibrated GSP-Spec [M/H] has a median offset of about 0.15 dex and a MAD of 0.26 dex against APOGEE DR17 for LMC stars, and the paper does not use it. XP regression for abundances is "too noisy" (Sect. 6.1.1-6.1.3, p. 15-17 of the same paper).
- **Crowded-field sources.** They have larger proper-motion errors than nominal sources and underestimated errors for bright stars ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 4, p. 5; Sect. 4.2.1, p. 10).

## Recommended practice

The base-sample query of the paper, for the LMC (Appendix A, p. 26 of [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md)); the SMC, M31 and M33 queries change the centre and radius, and the printed M31 and M33 queries have no $G$ cut:

```sql
SELECT * FROM gaiadr4.gaia_source AS g
WHERE DISTANCE(g.ra, g.dec, 81.28, -69.78) <= 15
AND g.parallax IS NOT NULL
AND g.phot_g_mean_mag IS NOT NULL
AND g.phot_bp_mean_mag IS NOT NULL
AND g.phot_rp_mean_mag IS NOT NULL
AND g.phot_g_mean_mag < 20.5
```

```sql
SELECT * FROM gaiadr4.lmc_smc_members
SELECT * FROM gaiadr4.m31_m33_members
```

:::{tip}
Our suggestion: replace `SELECT *` by a list of the columns you need, take members from the member tables rather than rerunning the classifier, and read their column names in the data model first. For M31 and M33, work with stacked samples in spatial bins, subtract a local quasar zero-point built from `gaia_crf4`, repeat the fit for blue and red stars, and quote the colour dependence as an additional systematic error.
:::

:::{note}
Our inference: the quasar-based zero-point approach is the best template in these papers for any small-angular-scale kinematics, for example a dwarf galaxy or a stream near a Local Group member, but the papers give no angular covariance function for the proper-motion systematics.
:::

## Open questions

- The column names and the exact membership flag of the two member tables are not given in the paper, and `lmc_smc_members` has known incorrect and missing values ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The LMC distance is 49.5 kpc in the text and 49.6 kpc in Table 1; the Fig. 8 caption gives a field of $\pm3$ deg, the text $\pm5$ deg, and bins of 2.5 degrees versus 2.5 arcmin ([Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md), Sect. 4.3, p. 12).
- Dwarf spheroidals and other Local Group galaxies beyond these four are not treated by these papers. Cepheids in NGC 6822 are counted in `vari_cepheid`, but no kinematic study is given.

## Sources

- [Jiménez-Arranz et al. 2026](../references/papers/jimenez_arranz2026_local_group.md): Magellanic Clouds, M31 and M33.
- [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md): crowded-field regions, including the LMC and SMC.
- [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md): Cepheids in Local Group galaxies.
- [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md) and [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md): parallax bias and astrometric systematics.
- [DR4 papers](https://www.cosmos.esa.int/web/gaia/dr4-papers), [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues), [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/).
