# Star clusters

Which star-cluster products are in DR4 (open and globular clusters), how were members selected, and what are the caveats? This page is for researchers who want to use the DR4 cluster membership lists, mean cluster parameters or the crowded-field data of globular clusters, including those who want a Galactic reference for distant and extragalactic globular clusters.

## In short

- The release paper on star clusters redetermines memberships for 3336 clusters (known open clusters plus new ones) and for 131 globular clusters, and lists 50 open clusters not in the DR3-based census of Hunt & Reffert 2024 ([Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md), Sect. 2.3, p. 5; Sect. 4, p. 9).
- Of the 50 new detections, 39 match older literature objects and 11 are new, named `GaiaDR4_OC_1` to `GaiaDR4_OC_11` (Sect. 2.3, p. 5). Their members are on average 3 times more concentrated in proper motion and 2.5 times in parallax than in DR3 (Sect. 2.3, p. 5-6).
- The cluster tables are performance-verification tables; the paper gives no archive table names, and the official site lists `cluster_members` and `cluster_means` as "Expected in 2027" ([DR4 data products](https://www.cosmos.esa.int/web/gaia/dr4)). Check which are available before relying on them.
- The recommended member cut is `probs_final_1 > 0.5` and `is_removed_lowess` not True; the photometric flag can wrongly remove members of crowded clusters (Sect. 3.4-3.5, p. 7-9).
- Quoted cluster parallax errors are formal random errors. A correlated systematic acts as a common offset and does not average down, so the errors are underestimated by a factor of 1.6 (at $|\beta|>45^\circ$) or 2.2 (at $|\beta|<45^\circ$) (Sect. 4, p. 10-11).
- For globular clusters, RVs reach about two magnitudes fainter, RV members more than double, and confirmed variables rise from about 3000 to nearly 70 000 (Sect. 9, p. 18).
- The crowded-field pipeline adds many sources in five globular cluster cores: in omega Cen, DR4 has 921 767 sources within 1 square degree against 401 659 in DR3 ([Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md), Sect. 9, p. 19), but these sources have lower astrometric precision and no colour ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 5.1, p. 11).
- No extragalactic clusters or ultra-compact dwarfs are treated in either paper.

## What is in the release

| Product | Content | Source |
| --- | --- | --- |
| Membership catalogue (Table A.1) | `source_id`, cluster, position, parallax, proper motions, `probs_final_0`, `probs_final_1`, `is_removed_lowess`, plus astrometric errors, correlations and photometry | Sect. 3-4 and App. A, p. 25 |
| Mean parameters (Table A.2) | Median position, parallax, proper motions, KDE radial velocity, their spreads and errors, `membership_source`, Jaccard similarity | Sect. 4, p. 10; App. A, p. 25 |
| Median [M/H] (Table A.3) | GSP-Spec `mh_gspspec_calib` median for 2199 clusters | Sect. 6.2, p. 13 |
| Isochrone ages (Tables A.4-A.7) | Ages, extinction, distance modulus and [M/H] for clusters with white dwarfs and for the 50 new clusters | Sect. 7, p. 13-15 |
| Cluster radial velocities (Tables A.8-A.9) | Variability-cleaned RVs for 180 clusters and per-star exclusion criteria | Sect. 8.1, p. 15-16 |

Source for the table: [Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md). The paper states that the tables "are made available only through the Gaia archive under performance verification" (footnote, p. 1) and that the full tables are at the CDS (App. A, p. 25). `membership_source` is `pyupmask_dr4` for clusters whose members were redetermined and `hunt_xmatched_dr4` for Hunt & Reffert 2023 members cross-matched to DR4 (Sect. 4, p. 10).

:::{note}
Our inference: the archive tables listed officially as `cluster_members` and `cluster_means` probably correspond to Tables A.1 and A.2, but the paper does not say so. See [Data products](../release/data_products.md) and [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues).
:::

Clusters are also used to calibrate the parallax bias: [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md) include globular and open clusters in the fit of the parallax bias, with CDS tables of accepted cluster members (Sect. 1 and Data availability, p. 2 and 18).

## How members were selected

- **Detection of new open clusters.** OCfinder, DBSCAN in $(\ell,b,\varpi,\mu_{\alpha*},\mu_\delta)$ on cells of 10 to 15 deg with minimum neighbour counts 8 to 16, on `gaia_source` stars with $G\le20$ in the anti-centre ($140^\circ<\ell<240^\circ$, $|b|<10^\circ$), with no astrometric quality cut because no DR4 spurious-solution classifier exists yet. It gave 1616 candidates; 826 matched Hunt & Reffert 2024 and 50 of the rest passed visual inspection (Sect. 2.1-2.3, p. 4-5).
- **Membership.** A modified pyUPMASK: 25 realisations with resampled astrometry, a Gaussian mixture in $(\mu_{\alpha*},\mu_\delta,\varpi)$ with $N_{\rm components}=N_{\rm input}//N_{\rm membs}$ ($N_{\rm membs}$ of 15 for open clusters, 10 or 7 for populous globular cluster fields) and a spatial veto. Stars have $G\le20$, except for globular clusters, which have no magnitude limit (Sect. 3.1, p. 6-7).
- **Phase 1.** After convergence, Gaussian components whose normalised centroid distance exceeds 2 are removed as unrelated overdensities; `probs_final_0` is the result before and `probs_final_1` after this step (Sect. 3.2, p. 7-8).
- **Photometric cleaning.** A LOWESS fit to the $G-G_{RP}$ versus $G_{BP}-G_{RP}$ diagram flags stars more than 5 sigma or 0.5 mag from the sequence; flagged stars stay in the table (Sect. 3.3, p. 7).
- **Globular clusters.** The 131 clusters of Vasiliev & Baumgardt 2021 give almost two million stars with probabilities and almost 400 000 with $p>0.7$ (Sect. 9, p. 17).
- **Mean parameters.** A maximum-likelihood Gaussian with full covariances, on stars that have `tentative_parallax_bias`, which is subtracted (median retention 95%), after 5-sigma MAD clipping. Radial velocities use stars with `radial_velocity_origin = all_source_rvs` and a KDE with bootstrap errors (Sect. 4, p. 10-11).

All items above are from [Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md).

## How good it is

| Quantity | Value | Source |
| --- | --- | --- |
| Proper-motion concentration of new clusters, DR4 relative to DR3 | mean 3 (range 1 to 5.3) | Sect. 2.3, p. 5-6 |
| Parallax concentration, same | mean 2.5 (range 1.1 to 5) | Sect. 2.3, p. 6 |
| Hunt & Reffert 2024 clusters recovered in the anti-centre | 826 of 1517 (54%); 60% of the 989 passing quality filters; 71% of the 813 with reliable DR4 members | Sect. 2.2, p. 5 |
| Mean GC RV minus Harris 1996 | $1.13\pm3.80$ km s$^{-1}$ | Sect. 9, p. 18 |
| Mean GC RV minus Baumgardt & Hilker 2018 | $0.16\pm1.63$ km s$^{-1}$ | Sect. 9, p. 18 |
| NGC 3201 members with RV, DR3 to DR4 | 6069 to 16 812 | Sect. 9, p. 18 |
| Variable stars among GC members, DR3 to DR4 | about 3000 to nearly 70 000 | Sect. 9, p. 18 |

Source: [Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md). The recovery fractions are not completeness estimates, as the authors state. Internal kinematics: the rotation of NGC 7654 and the expansion of NGC 6811, only tentative in DR3, are unambiguous in DR4 (Sect. 5.2, p. 12).

## Globular clusters and crowding

Gaia's nominal processing fails in dense cores, and five of the nine crowded-field regions are globular clusters: omega Cen, 47 Tuc, M4, M22 and NGC 4372 ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Table 1, p. 2). Source counts within 15 arcmin, DR3 to DR4, are given in [Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md) (Sect. 9, p. 19-20; Fig. C.1, p. 30):

| Cluster | DR3 | DR4 |
| --- | --- | --- |
| omega Cen | 196 456 | 694 928 |
| 47 Tuc | 126 366 | 264 617 |
| M4 | 47 886 | 52 198 |
| M22 | 212 058 | 369 901 |
| NGC 4372 | 48 252 | 56 139 |

DR3 recovers essentially no sources fainter than $G\sim17.5$ in the inner few arcminutes of omega Cen (Sect. 9, p. 20). The crowded-field catalogue is "fairly complete down to $G=20$" for densities above $10^7$ sources per square degree in globular clusters, and adds many sources as bright as $G=18$ ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 4.1, p. 7). For Galactic globular clusters this is the first all-sky-consistent source list that reaches their cores. See [Crowded fields](../core/crowded_fields.md).

## Caveats

:::{warning}
Quoted cluster parallax errors are formal random errors. A spatially correlated parallax systematic acts as a common offset over a cluster and "does not average down with the number of members". Using the recipe of Lindegren et al. 2026 (a private communication in the paper), the reported errors are underestimated by a factor of 1.6 for $|\beta|>45^\circ$ and 2.2 for $|\beta|<45^\circ$, because the systematic term is larger at low ecliptic latitude. No floor in mas is printed ([Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md), Sect. 4, p. 10-11). The published error model is in [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md): the random error falls as $N^{-1/2}$ but the systematic error falls only with the angular size of the sample (Sect. 6.3, p. 17).
:::

- **LOWESS flag.** The photometric errors do not capture crowding and blending, so true members of crowded clusters can be flagged (example IC 1311); use the astrometric selection when completeness matters (Sect. 3.5, p. 8-9).
- **Phase 0 versus phase 1.** Phase 1 is more restrictive and can drop faint stars with large parallax errors. A Jaccard similarity of about 0.8 or more means phase 0 is consistent; low values mean phase 0 may contain a neighbouring cluster (Sect. 3.4, p. 8).
- **Sparse clusters.** The spatial veto is uncertain below about 30 candidate members (Sect. 3.5, p. 9).
- **Reported spreads.** The standard deviations in Table A.2 are measured spreads of member values, not intrinsic dispersions (Sect. 4, p. 10).
- **RUWE.** The DR2 and DR3 `ruwe` thresholds are not calibrated for DR4, and the paper did not cut on it (Sect. 9, p. 18). The official data model prefers `astrometric_gof_al` ([DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)).
- **Crowded-field sources.** No BP/RP photometry, pseudocolour not usable as a colour, bright-star errors underestimated, and `has_epoch_photometry` wrongly false for all of them ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 5.1, p. 11; App. B.5, p. 17).
- **Near the Galactic centre.** Dust and crowding, not astrometric precision, limit cluster detection, so the DR4 gains do not apply directly (Sect. 2, p. 4 of the cluster paper).
- **Demonstration memberships.** The globular cluster lists are "built for demonstration purposes" and are more restrictive than those of Vasiliev & Baumgardt 2021 and Hunt & Reffert 2024 (Sect. 9, p. 17 of the cluster paper).

## Recommended practice

The paper's recommended member selection (Sect. 3.4, p. 7, Eqs. 4-5), as a pseudo-condition; the printed text shows "is_removed_lowess , True", which we read as "not equal to True":

```text
probs_final_1 > 0.5
is_removed_lowess != True
```

This keeps stars without enough photometry for the cleaning (`is_removed_lowess` is NaN). For a sample whose cleaning was evaluated, use `probs_final_1 > 0.5` and `is_removed_lowess = False`. A reliable crowded-field query for omega Cen, verbatim from App. E, p. 17 of [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md):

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

The paper's variable-star selection for globular clusters uses `ipd_frac_multi_peak <= 10` and `phot_variable_flag = VARIABLE` in `gaia_source`, and no RUWE cut (Sect. 9, p. 18 of the cluster paper).

:::{tip}
Our suggestion: for a cluster mean parallax, subtract `tentative_parallax_bias` per star, then inflate the error with the correlated term of [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md) rather than with the simple factors above. For distant or extragalactic-adjacent systems, take the Galactic globular cluster list as a comparison sample, apply the same blend rejection (`ipd_frac_multi_peak`), and do not treat the LOWESS flag as a pass or fail test in crowded fields.
:::

## Extragalactic relevance

Neither paper treats clusters outside the Milky Way, ultra-compact dwarfs or marginally resolved sources, and neither discusses astrometric excess noise or the BP/RP excess for such sources. The Magellanic Cloud regions of the crowded-field catalogue were validated with HST catalogues of LMC and SMC clusters ([Mints et al. 2026](../references/papers/mints2026_crowded_fields.md), Sect. 4.1, p. 7). Cepheids in globular clusters and dwarf spheroidals (84 type II and 52 anomalous) appear in the "All Sky" part of `vari_cepheid` ([Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md), Sect. 5.2, p. 11). See [Local Group](local_group.md) and [Extended sources](extended_sources.md).

:::{note}
Our inference: the transferable lessons for compact stellar systems in other galaxies are the common-offset parallax error that does not average down over a system's size, the crowding sensitivity of photometric membership cleaning, and the blend filter `ipd_frac_multi_peak`.
:::

## Open questions

- Archive table names and release status of the cluster tables; the official site lists `cluster_members` and `cluster_means` as expected in 2027.
- The paper cites the Lindegren et al. 2026 error budget as a private communication; the published version gives a different formulation.
- The number of open clusters with 6D data is 4119 in the abstract and 3650 in the conclusions (Sect. 6.1, p. 12; Sect. 10, p. 21).
- The photometric recalibration sentence for globular clusters in Sect. 9 (p. 18) has a garbled band name.

## Sources

- [Castro-Ginard et al. 2026](../references/papers/castro_ginard2026_star_clusters.md): star clusters.
- [Mints et al. 2026](../references/papers/mints2026_crowded_fields.md): crowded-field catalogue.
- [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md): parallax bias and its covariance.
- [Ripepi et al. 2026](../references/papers/ripepi2026_cepheids.md): Cepheids in clusters and external systems.
- [DR4 data products](https://www.cosmos.esa.int/web/gaia/dr4), [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues), [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/).
