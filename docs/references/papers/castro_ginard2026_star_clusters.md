# Gaia Collaboration, Castro-Ginard et al. 2026: star clusters

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Castro-Ginard, A., Moreira, S., Poggio, E., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Star clusters. Detection, dynamics, and stellar variability |
| DOI | [10.1051/0004-6361/202663009](https://doi.org/10.1051/0004-6361/202663009) |
| Local copy | `aa63009-26.pdf`, 30 pages, manuscript dated 2026-11-11 |
| Bibliography key | `castro_ginard2026_star_clusters` |
| Topics | Open clusters, globular clusters, cluster membership, internal kinematics, variability |
| Used on | [Star clusters](../../extragalactic/star_clusters.md) |

## What the paper delivers

The paper showcases DR4 for Galactic star clusters (abstract, p. 1). It searches the Galactic anti-centre for open clusters (OCs) and finds 50 not in the DR3-based census of Hunt & Reffert 2024: 39 re-detections of literature objects and 11 new ones (Sect. 2.3, p. 5). It redetermines memberships for 3336 clusters (known OCs plus the new ones) and for 131 globular clusters (GCs) (Sect. 3-4, p. 5-9). It then derives mean parallaxes, PMs and radial velocities, internal velocity fields, isochrone ages, population kinematics and chemistry, and Halpha variability. The last section shows GC gains: more RV members, a variable-star census growing from about 3000 to nearly 70 000, and more sources in crowded GC cores (Sect. 9, p. 17-20).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| Table A.1 | Membership catalogue with `source_id`, cluster, RA, Dec, parallax, PMs, `probs_final_0`, `probs_final_1`, `is_removed_lowess` | Sect. 3-4, App. A, p. 25 |
| Table A.2 | Mean astrometric and RV parameters per cluster, `membership_source`, phase 0 versus phase 1 Jaccard similarity | Sect. 4, p. 10; App. A, p. 25 |
| Table A.3 | Median GSP-Spec [M/H] per cluster (2199 clusters), from `mh_gspspec_calib` in `ap_rvs` | Sect. 6.2, p. 13 |
| Tables A.4-A.7 | Isochrone fits for OCs hosting white dwarfs and for the 50 new OCs | Sect. 7, p. 13-15 |
| Tables A.8-A.9 | Cluster RVs and per-star exclusion criteria for 180 clusters | Sect. 8.1, p. 15-16 |

The paper says the tables "are made available only through the Gaia archive under performance verification" (footnote, p. 1) and also that the full tables are available at the CDS (App. A, p. 25). It does not print the archive table names. Our inference: these are the tables that the official site lists as `cluster_members` and `cluster_means`, "Expected in 2027"; confirm on the archive.

Counts and definitions: 3336 clusters with memberships (Sect. 4, p. 9); 131 GCs from Vasiliev & Baumgardt 2021, almost two million stars with probabilities and almost 400 000 with $p>0.7$ (Sect. 9, p. 17); 50 377 752 sources searched in the anti-centre (Sect. 2.1, p. 4). `membership_source` is `pyupmask_dr4` for clusters whose membership was redetermined here and `hunt_xmatched_dr4` for Hunt & Reffert 2023 members cross-matched to DR4 (Sect. 4, p. 10). The paper also uses columns of other tables: `tentative_parallax_bias`, `ipd_frac_multi_peak`, `phot_variable_flag` and `phot_variable_best_class` in `gaia_source`, `radial_velocity_origin = all_source_rvs`, the `nss_*`, `vari_*` and `rvs_two_body_orbit` tables (Sect. 4, p. 10; Sect. 8.1, p. 15-16; Sect. 9, p. 18).

## Method

- **Detection.** OCfinder: DBSCAN in $(\ell,b,\varpi,\mu_{\alpha*},\mu_\delta)$ on overlapping cells of size $L\in[10,15]$ deg with $\mathrm{minPts}\in[8,16]$, and $\epsilon$ set per cell from a field-only simulation. The input has valid G, G_BP, G_RP, positive parallax and $G\le20$, with no astrometric quality cut because no DR4 spurious-solution classifier exists yet (Sect. 2.1, p. 4-5). Of 1616 candidates, 826 match Hunt & Reffert 2024, 790 do not, and 50 pass visual inspection. Thirty-nine of the 50 match the Unified Cluster Catalogue; the other 11 are named `GaiaDR4_OC_1` to `GaiaDR4_OC_11` (Sect. 2.2-2.3, p. 5).
- **Membership.** A modified pyUPMASK with 25 realisations that resample the astrometry. A Gaussian mixture in $(\mu_{\alpha*},\mu_\delta,\varpi)$ has $N_{\rm components}=N_{\rm input}//N_{\rm membs}$ components, with $N_{\rm membs}=15$ for OCs and 10 or 7 for populous GC fields, followed by a spatial veto. Sources have $G\le20$, with no limit for GCs (Sect. 3.1, p. 6-7).
- **Phase 1.** After convergence, Gaussian components whose normalised centroid distance $D=(\sum_x Z_x^2)^{1/2}$ exceeds 2 are removed, with $Z_x=(x_{\rm centroid}-x_{\rm catalogued})/s_x$ (Sect. 3.2, p. 7-8).
- **Photometric cleaning.** A LOWESS fit to the $G-G_{RP}$ versus $G_{BP}-G_{RP}$ diagram flags stars more than 5 sigma or 0.5 mag from the sequence. Flagged stars stay in the tables (Sect. 3.3, p. 7).
- **Mean parameters.** Maximum-likelihood Gaussian in $(\varpi,\mu_{\alpha*},\mu_\delta)$ with full covariances, only for stars with `tentative_parallax_bias`, which is subtracted (median retention 95%), plus 5-sigma MAD clipping. RVs use a KDE with 5-fold cross-validated bandwidth and 1000 bootstraps (Sect. 4, p. 10-11).
- **Internal kinematics.** Gaussian-process velocity fields after perspective correction and bulk-motion removal, using $p>0.5$ members with $G<19$ (Sect. 5.1, p. 11-12).
- **GC variables.** Stars with `ipd_frac_multi_peak <= 10` and `phot_variable_flag = VARIABLE`, with no RUWE cut (Sect. 9, p. 18).

## Results and validation

- **New clusters.** Member PMs and parallaxes are on average 3 times (range 1 to 5.3) and 2.5 times (range 1.1 to 5) more concentrated than in DR3. This lifts the clusters above the OCfinder density threshold (Sect. 2.3, p. 5-6). Of 48 clusters with reliable fits, distances are 1.9 to 10.7 kpc (mean 4.3) and $\log t$ spans 7 to 9.6; only 7 exceed $\log t=9$ (Sect. 2.3, p. 6).
- **Recovery of known clusters.** OCfinder recovers 826 of 1517 Hunt & Reffert 2024 clusters in the footprint (54%), 60% of the 989 passing their quality filters and 71% of the 813 with reliable DR4 memberships. The authors state these are not completeness estimates (Sect. 2.2, p. 5).
- **Parallax systematics.** The tabulated errors are formal random errors. A spatially correlated parallax systematic acts as a common offset over a cluster, "does not average down with the number of members" and sets an accuracy floor independent of richness. Using the recipe of Lindegren et al. 2026 (private communication), the reported parallax errors are underestimated by a factor of 1.6 for $|\beta|>45^\circ$ and 2.2 for $|\beta|<45^\circ$ (Sect. 4, p. 10-11). No absolute floor in mas is printed.
- **Internal kinematics.** The rotation of NGC 7654 and the expansion of NGC 6811, only tentative in DR3, are unambiguous in DR4; with Hunt & Reffert members the signal is weaker or absent (Sect. 5.2, p. 12).
- **Population studies.** A sign-alternating $V_R$ ridge pattern in $V_\phi$ versus $R$ for OCs with 6D data, and a low-scatter [M/H] gradient from 2199 clusters (Sect. 6, p. 12-13). Halpha variability gives 89 variable sources (abstract, p. 1).
- **GCs.** For NGC 3201 the RV members rise from 6069 (DR3) to 16 812 (DR4) and RVs reach $G\lesssim17$ instead of 15. Mean GC RVs agree with Harris 1996 at $1.13\pm3.80$ km s⁻¹ and with Baumgardt & Hilker 2018 at $0.16\pm1.63$ km s⁻¹ (Sect. 9, p. 18). Confirmed variables in GC members rise from almost 3000 to almost 70 000, of which about 50 000 are unclassified, more than 10 000 short-period pulsators, 3000 long-period variables and about 1700 RR Lyrae; M4 goes from 91 to more than 1000 (Sect. 9, p. 18).
- **Crowded GC cores.** Within 1 square degree of omega Cen there are 921 767 sources in DR4 and 401 659 in DR3 (Sect. 9, p. 19). Within 15 arcmin the totals (DR3 to DR4) are: omega Cen 196 456 to 694 928 (Fig. 20); 47 Tuc 126 366 to 264 617; M4 47 886 to 52 198; M22 212 058 to 369 901; NGC 4372 48 252 to 56 139 (Fig. C.1, p. 30). DR3 recovers essentially no sources fainter than $G\sim17.5$ in the inner few arcminutes of omega Cen (Sect. 9, p. 20).

## Caveats and usage advice

The recommended selection is (Sect. 3.4, p. 7, Eqs. 4-5; the text prints "is_removed_lowess , True", read here as "not equal to True"):

```text
probs_final_1 > 0.5
is_removed_lowess != True
```

This keeps stars whose photometric cleaning could not be evaluated (`is_removed_lowess` is NaN). For a sample with the cleaning evaluated, use `probs_final_1 > 0.5` and `is_removed_lowess = False` (Sect. 3.4, p. 7-8).

- The LOWESS flag does not capture scatter from crowding and blending, so genuine members of crowded clusters can be flagged (example IC 1311). For maximum completeness in crowded clusters use the astrometric selection and treat the flag as optional (Sect. 3.5, p. 8-9).
- Phase 1 is more restrictive than phase 0 and can drop faint stars with large parallax errors. A Jaccard similarity of about 0.8 or more means phase 0 is consistent with phase 1; low values mean phase 0 may include a neighbouring cluster or heavy contamination (Sect. 3.4, p. 8).
- The spatial veto is uncertain for clusters with fewer than about 30 candidate members. The pipeline favours reliability and traceability over completeness (Sect. 3.5, p. 9).
- The standard deviations in Table A.2 are spreads of member measurements, not intrinsic dispersions (Sect. 4, p. 10).
- RUWE thresholds from DR2 and DR3 are not calibrated for DR4, and a DR4 equivalent has not yet been characterised (Sect. 9, p. 18). Our inference: this agrees with the official advice to use `astrometric_gof_al` instead of `ruwe`.
- Towards the Galactic centre, dust and crowding rather than astrometric precision limit detection, so the DR4 gain is not expected to apply directly there (Sect. 2, p. 4; Sect. 2.3, p. 6).
- The GC memberships are "built for demonstration purposes" and are more restrictive than Vasiliev & Baumgardt 2021 or Hunt & Reffert 2024 (Sect. 9, p. 17). A full completeness analysis of the crowded GC fields is out of scope (Sect. 9, p. 19).

## Extragalactic relevance

None stated in the paper. It treats no extragalactic clusters, ultra-compact dwarfs or marginally resolved sources, and says nothing on astrometric excess noise or BP/RP flux excess. The only extragalactic remarks are about the Sagittarius dwarf as a perturber of the disc (Sect. 6.1, p. 11) and RR Lyrae as a bridge between Galactic and extragalactic distance scales (Sect. 1, p. 3). Our inference: the methods that transfer to distant compact systems are the joint astrometric-plus-spatial membership, the parallax floor that does not average down over a system's angular size (Sect. 4, p. 10-11), the crowding caveat on photometric cleaning (Sect. 3.5, p. 8-9) and the use of `ipd_frac_multi_peak` as a blend filter (Sect. 9, p. 18). The 131-GC membership list is a Galactic GC reference sample.

## Where to look in the paper

- Fig. 1 (p. 6): DR3 versus DR4 for CWNU 3282 and `GaiaDR4_OC_1`. Fig. 2 (p. 8): phase 1 examples. Fig. 3-4 (p. 9): LOWESS cleaning and its failure in IC 1311.
- Fig. 5-6 (p. 12): velocity fields of NGC 7654 and NGC 6811. Fig. 7-9 (p. 12-13): ridges and [M/H] gradient.
- Fig. 12-14 (p. 15-16): RV cleaning with variability and binarity.
- Fig. 17-19 (p. 19): NGC 3201 DR3 versus DR4, mean GC RVs, M4 variables. Fig. 20-21 (p. 20): omega Cen core. Fig. C.1-C.2 (p. 30): the other four crowded-field GCs.
- Appendix A (p. 25-29): Tables A.1-A.9.

## Errata and open questions

- The abstract and Sect. 6.1 (p. 12) quote 4119 OCs with 6D data, but Sect. 10 (p. 21) says 3650.
- The photometric recalibration sentence in Sect. 9 (p. 18) reads "about 0.02 mag in G and G_BP and about 0.09 mag in G_BP"; one band name is garbled.
- The archive table names and release status of the cluster tables are not given in the paper; see Data products.
- The Lindegren et al. 2026 error budget is cited as a private communication, so the parallax floor cannot be checked in the paper.
