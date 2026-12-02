# Gaia Collaboration, Jiménez-Arranz et al. 2026: Magellanic Clouds, M31 and M33

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Jiménez-Arranz, Ó., Fouesneau, M., McMillan, P. J., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. From the Magellanic Clouds to M31 and M33 |
| DOI | [10.1051/0004-6361/202662982](https://doi.org/10.1051/0004-6361/202662982) |
| Local copy | `aa62982-26.pdf`, 33 pages, manuscript dated 2026-10-30 |
| Bibliography key | `jimenez_arranz2026_local_group` |
| Topics | Local Group galaxies, Magellanic Clouds, M31 and M33 kinematics, proper-motion systematics |
| Used on | [Local Group](../../extragalactic/local_group.md) |

## What the paper delivers

This is a performance verification paper (Sect. 1, p. 2; Sect. 7, p. 17). It uses the LMC, SMC, M31 and M33 (distances about 50 to 850 kpc) as benchmarks for DR4 astrometry and spectroscopy (abstract, p. 1). Milky Way foreground is removed with neural-network classifiers, the clean samples are compared with DR3, and flat-disc kinematic models are fitted to the LMC, M31 and M33. The paper reports a warped LMC disc, detected rotation in M31 and M33 with new systemic proper motions (PMs), and an approximately radial expansion of the SMC (abstract, p. 1; Sect. 8, p. 18-19). It also tests the crowded-field (SIF) sources in the LMC bar and the limits of GSP-Phot, GSP-Spec and XP-regression abundances for LMC and SMC stars (Sect. 5-6, p. 14-17).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `gaiadr4.lmc_smc_members` | LMC and SMC membership results: probabilities, in-plane coordinates and velocities, and dedicated GSP-Phot parameters | Sect. 7, p. 17 |
| `gaiadr4.m31_m33_members` | Membership results, astrometry and dedicated GSP-Phot parameters for M31 and M33 | Sect. 7, p. 17 |
| `gaiadr4.gaia_source` | Parent table of every base sample, with the new per-source column `tentative_parallax_bias` | Sect. 2.1, p. 3; Sect. 3, p. 6 |
| `gaiadr4.gaia_crf4` | CRF4 quasars, joined on `source_id`, used to map PM zero-points | Sect. 4.3, p. 11 |

Neither member table duplicates columns already in `gaiadr4.gaia_source` or in the standard GSP-Phot table `gaiadr4.ap_xp` (Sect. 7, p. 17). The classifier score $S$ is published in these tables (footnote 2, p. 4). The paper gives no column names for them, only `SELECT *` examples (Appendix A, p. 26). Our inference: both member tables are performance-verification tables, so check the archive data model and the known-issues page, which lists incorrect and missing values in `lmc_smc_members`.

Sample sizes (Sect. 2.1-2.2, p. 3-4; Tables 1-2):

| Galaxy | Cone and cut | Base sample | Clean sample (S > 0.01) | With line-of-sight velocity |
| --- | --- | --- | --- | --- |
| LMC | 15 deg, G < 20.5 | 20 005 601 | 14 013 185 | 209 766 |
| SMC | 10 deg, G < 20.5 | 4 231 915 | 2 356 728 | 31 659 |
| M31 | 2.5 deg | 275 579 (114 657 after elliptical cut) | 52 190 | 33 |
| M33 | 1.5 deg | 67 105 (32 595 after elliptical cut) | 28 236 | 22 |

Adopted centres in degrees (Table 1, p. 3): LMC (81.28, -69.78), SMC (12.75, -73.12), M31 (10.68, 41.27), M33 (23.46, 30.66). Distances in kpc: 49.6, 62.8, 785 and 840.

## Method

- **Selection.** Base samples come only from `gaia_source`, "prioritising astrometric reliability and homogeneity" (Sect. 2.1, p. 3). The ADQL is in the Caveats section below.
- **LMC and SMC classifier.** An MLP with three hidden layers (6, 3, 2 neurons) on 11 inputs (positions, parallax and error, PMs and errors, G, G_BP, G_RP). It is trained on Gaia Object Generator simulations from `gaiadr4.gaia_source_simulation`. The threshold $S_{\rm cut}=0.01$ is the DR3 "complete" value, now called "clean" (Sect. 2.2.1, p. 2-3).
- **M31 and M33 classifier.** No simulations exist, so the training set is a polygon region of a UMAP embedding of the astrometric and photometric observables. Negatives are random Milky Way stars from the same footprint. The network has two hidden layers (64, 32). It is applied only to elliptical-cut subsamples: $q=1/2$, position angle 53 deg (M31); $q=0.5/0.7$, 65 deg (M33) (Sect. 2.2.2, p. 3).
- **Disc model.** Flat rotating disc with centre, distance, bulk motion, inclination $i$, orientation $\Omega$ and rotation curve (Eq. 1, Sect. 4.1, p. 7):

```{math}
v_\phi(R) = v_0 \left[ 1 + (r_0/R)^{\alpha_{RC}} \right]^{-1/\alpha_{RC}}
```

- **Fitting.** On-sky binned medians (Table 5, p. 8), with systematic floors of 0.01 mas yr⁻¹ per PM component and 2.5 km s⁻¹ added in quadrature, and $W_{\rm los}=10$ for the LMC (Sect. 4.1, p. 8). For M31 and M33 only the bulk PM, $i$, $\Omega$ and $v_0$ are free; the centre, $V_{{\rm los},0}$ (-300 and -180 km s⁻¹), $r_0$ (6.85 and 1.47 kpc) and $\alpha_{RC}=2$ are fixed. Statistical errors come from 5000 bootstrap resamples (Sect. 4.3, p. 12).
- **Quasar zero-points.** CRF4 quasars are projected with a gnomonic projection and binned in 501 x 501 circular bins of radius about 2.5 arcmin; the bin medians are the local PM zero-point (Sect. 4.3, p. 11-12).
- **SMC.** No disc model. Red giant stars are used after removing the bulk motion and the perspective contraction, with $D=62.8$ kpc and $V_{{\rm los},0}=145.6$ km s⁻¹ (Sect. 4.4, p. 13).

## Results and validation

- **Classifier performance.** On simulations the LMC ROC and precision-recall AUC are both 0.9997; M31 0.9994 and 0.9993; M33 0.9998 for both (Sect. 2.3, p. 4). The RR Lyrae completeness is 95.1% for the LMC and 95.0% for the SMC (Table 3, p. 4). Milky Way contamination is about 2% for the LMC and SMC (a lower limit) and about 15% (M31) and 18% (M33) as upper limits from only 33 and 22 stars (Sect. 2.3, p. 4-5).
- **DR3 versus DR4.** The LMC line-of-sight sample grows from about 31k to about 210k, and the SMC from about 4k to about 32k. The parallax and PM scanning-law sawtooth is strongly suppressed. The M31 bulge is recovered, and background quasars appear near zero PM (Sect. 3, p. 6-7). The clean M31 and M33 samples grow from 48 361 and 19 863 to 52 190 and 28 236 (Sect. 3, p. 6-7).
- **Quasar zero-point maps.** The amplitude of the PM zero-point fluctuations traced by quasars across the M31 field drops by a factor of about 3 from DR3 to DR4 (Sect. 4.3, p. 12; Sect. 8, p. 18).
- **LMC.** Table 4 (p. 8) gives centre $(80.98^{+0.33}_{-0.07}, -69.30^{+0.04}_{-0.14})$ deg, $(\mu_{\alpha*,0},\mu_{\delta,0})=(1.843^{+0.006}_{-0.002}, 0.347^{+0.015}_{-0.004})$ mas yr⁻¹, $V_{{\rm los},0}=266^{+1}_{-0}$ km s⁻¹, $i=28.5^{+5.7}_{-2.8}$ deg, $\Omega=318\pm7$ deg, $v_0=76^{+7}_{-3}$ km s⁻¹, $r_0=2.7^{+0.4}_{-0.1}$ kpc and $\alpha_{RC}=3.9^{+2.4}_{-1.0}$ (uncertainties systematic). The inclination changes from 34.08 to 28.5 deg almost entirely because line-of-sight velocities are now included (Sect. 4.2, p. 9). Per-ring fits give $i\sim15$ deg at 1 kpc rising to $\sim33$ deg, and $\Omega$ from $\sim300$ to $\sim320$ deg across the bar, consistent with a warp (Sect. 4.2, p. 10-11). The typical in-plane velocity uncertainty falls from about 70 to about 25 km s⁻¹ (Sect. 4.2, p. 9).
- **M31.** Systemic PM $(19^{+2}_{-7},-68^{+2}_{-17})\,\mu$as yr⁻¹ (statistical errors; systematic $^{+1}_{-2}$ and $^{+5}_{-4}$), $i=80.0^{+5.2}_{-3.2}$ deg, $\Omega=37\pm2$ deg, $v_0=221^{+210}_{-21}$ km s⁻¹ (Table 4, p. 8; Sect. 4.3, p. 12). The inclination is larger than the H I value of 74 deg, and the large upper error on $v_0$ is correlated with $i$ (Sect. 4.3, p. 12-13).
- **M33.** Systemic PM $(67\pm4, 9^{+3}_{-6})\,\mu$as yr⁻¹, $i=56.7^{+14.2}_{-8.1}$ deg, $\Omega=211^{+14}_{-8}$ deg, $v_0=108^{+21}_{-27}$ km s⁻¹ (Table 4, p. 8), compatible with $i=52$ deg and $\Omega=202$ deg from optical kinematics (Sect. 4.3, p. 13).
- **Comparison with DR3.** The DR3 values of Rusterucci et al. 2024a, $(47\pm12\pm51, -29\pm9\pm36)$ for M31 and $(67\pm13\pm55, -11\pm10\pm35)$ for M33 in $\mu$as yr⁻¹, are consistent with DR4 within the DR3 systematics (Sect. 4.3, p. 13).
- **SMC.** The PM field shows a coherent, mostly radial expansion that grows by about 50 $\mu$as yr⁻¹ per degree, about 14 km s⁻¹ kpc⁻¹ (Sect. 4.4, p. 14).
- **Crowded field.** In the SIF image region of the LMC bar, the `crowded_field_source` table adds 50 103 sources to the 40 175 from standard processing (Sect. 5, p. 15).

## Caveats and usage advice

- The M31 systemic PM differs from Wu et al. 2025, especially in declination. Blue and red stars give different systemic motions: M31 blue $(34^{+7}_{-18}, -25^{+1}_{-41})$ and red $(34^{+8}_{-17}, -56^{+21}_{-10})\,\mu$as yr⁻¹; M33 blue $(64^{+18}_{-2}, 12^{+8}_{-12})$ and red $(71^{+11}_{-9}, 6^{+14}_{-5})$. The listed systematic errors do not include this selection dependence (Sect. 4.3, p. 13; Sect. 8, p. 18-19).
- The PMs of M31 and M33 stars lie "very close to the astrometric precision limit of the Gaia mission". Spatial variations of the PM zero-point can mimic or cancel the rotation, so the quasar zero-point characterisation is a prerequisite (Sect. 4.3, p. 11). The paper gives no numerical floor at small angular scales.
- The $V_{\rm los}$ contamination estimates for M31 and M33 are upper limits from very few bright stars (Sect. 2.3, p. 4-5). The LMC-SMC bridge is not recovered reliably (Sect. 3, p. 6).
- For DR4 parallaxes use `tentative_parallax_bias`; DR3 used a uniform -0.02 mas. Structure in the parallax maps coincident with the LMC bar, spiral arm and inner SMC "likely reflect residual biases" (Sect. 3, p. 6-7).
- Standard GSP-Phot converges to foreground dwarf solutions for these stars. Use the dedicated reprocessing (distance priors 49.6, 62.8, 785 and 840 kpc, no magnitude limit) stored in the member tables (Sect. 6.1.1, p. 15-16).
- GSP-Spec calibrated [M/H] for LMC stars has a median offset of about 0.15 dex and MAD 0.26 dex against APOGEE DR17; the paper does not use GSP-Spec metallicities and says a dedicated calibration is needed. Effective temperatures and surface gravities are reliable for thousands of sources (Sect. 6.1.3, p. 17). XP regression with XGBoost gives abundances "too noisy" for the LMC (Sect. 6.1.2, p. 16-17).
- CF sources have larger PM uncertainties than nominal ones (Sect. 5, p. 15-16; Fig. 13). The underestimated crowded-field PM errors of Fabricius et al. 2021 are not addressed (Sect. 4.2, p. 9).
- The axisymmetric model may explain the drop in $v_\phi$ beyond about 6 kpc in the lopsided, warped LMC. The flat outer curve assumed for M31 and M33 may not match the gas curves (Sect. 4.2, p. 10; Sect. 4.3, p. 13-14).

Base-sample ADQL (LMC; the SMC, M31 and M33 queries change only the centre, the radius and, for the SMC, the same G cut; the printed M31 and M33 queries have no G cut) (Appendix A, p. 26):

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

The elliptical cut for M31 and M33 (footnote 8, p. 26) is not in the printed queries. Members are defined by $S>0.01$ (Sect. 2.2.1, p. 3).

## Extragalactic relevance

This paper is the template for resolved-star work in Local Group galaxies: classifier-based foreground removal, quasar-based PM zero-point maps from CRF4, and stacking stars in spatial bins to reach micro-arcsecond-per-year systemic motions (Sect. 4.3, p. 11-13). M31 and M33 are at the sensitivity limit of Gaia (Sect. 8, p. 18). The paper does not discuss globular clusters or ultra-compact dwarfs, and it does not discuss RUWE, IPD parameters or excess noise. Our inference: the quasar zero-point maps are the best guide in these three papers to how strongly PM systematics vary on arcminute-to-degree scales, but the paper does not give the angular covariance.

## Where to look in the paper

- Table 1-3 (p. 3-4): centres, clean-sample properties, RR Lyrae completeness.
- Fig. 1-2 (p. 5-6): DR3 versus DR4 maps. Fig. 3 (p. 7): PM distributions.
- Table 4-5 (p. 8): fit results and binning. Fig. 4-7 (p. 10-11): LMC kinematics and warp.
- Fig. 8 (p. 12): quasar PM zero-point maps over M31 (Fig. E.1 for M33).
- Fig. 9-11 (p. 14-15): rotation curves, line-integral-convolution PM fields, SMC expansion.
- Fig. 12-13 (p. 16): crowded-field comparison in the LMC bar. Fig. 14 (p. 18): blue and red populations.
- Appendix A (p. 26): ADQL. Appendix F (p. 31): RV-selected LMC sample using `rv_median_robust`.

## Errata and open questions

- The LMC distance is 49.5 kpc in Sect. 1 (p. 1) and Sect. 4.1 (p. 7) but 49.6 kpc in Table 1 (p. 3); the difference is probably rounding.
- The quasar map field is "$\pm5$ deg" in Sect. 4.3 (p. 12) but "$\pm3$ deg" with bins "of 2.5 degrees" in the Fig. 8 caption (p. 12); the bin size is 2.5 arcmin in the text.
- The recipe for applying the zero-point maps to the stellar PMs is not given beyond the Fig. 8 caption (p. 12).
- The column names of both member tables and the value ranges of the score are not in the paper. The known-issues page lists incorrect and missing values in `lmc_smc_members`.
- The CRF4 paper (Gerlach et al., in preparation) is cited for the lower systematic floor (Sect. 1, p. 2) but is not yet available to check.
