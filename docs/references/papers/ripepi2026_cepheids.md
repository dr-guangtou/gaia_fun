# Ripepi et al. 2026: Cepheids

| Item | Value |
| --- | --- |
| Citation | Ripepi, V., Molinaro, R., Clementini, G., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Specific processing and validation of all-sky RR Lyrae and Cepheid stars: The Cepheid sample |
| DOI | [10.1051/0004-6361/202662721](https://doi.org/10.1051/0004-6361/202662721) |
| Local copy | `aa62721-26.pdf`, 31 pages, manuscript dated 2026-10-13 |
| Bibliography key | `ripepi2026_cepheids` |
| Topics | Cepheids, period–luminosity relations, Local Group galaxies |
| Used on | [Variability](../../core/variability.md), [Local Group](../../extragalactic/local_group.md) |

## What the paper delivers

The paper describes the DR4 `vari_cepheid` table, produced by the specific object study (SOS) Cep&RRL pipeline from the multi-band epoch photometry and radial velocities, after visual inspection and re-classification (abstract, p. 1). The initial table has 19 339 Cepheids; 30 were found to be non-Cepheids (16 binaries, 10 RR Lyrae, 4 too noisy), leaving 19 309 (abstract, p. 1; Sect. 4.3, p. 9). The sample spans the LMC, SMC, M31, M33, NGC 6822 and an "All Sky" region that holds the Milky Way, clusters and many external galaxies (abstract, p. 1). The text of the extracted PDF carries template "received 1996" dates; ignore them.

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `vari_cepheid` | Cepheid type and mode, periods, mean magnitudes, amplitudes, Fourier parameters, metallicity, quality indices, orbit and `binarity_flag` | Table A.3, p. 29 |
| `rvs_epoch_parameters_single`, `rvs_epoch_parameters_double` | Epoch radial velocities and epoch $G_{RVS}$ magnitudes (not produced by this paper) | Sect. 3, p. 7 |
| CDS Tables 4, 5, 7, 10 | Multi-mode DCEPs, revised classification with `OK`/`UNCERTAIN` flags, 364 Cepheid and RR Lyrae double members, Cepheids in external systems | Data availability, p. 21 |

Main columns of `vari_cepheid` (Table A.3, p. 29): `type_best_classification` (T2CEP, DCEP or ACEP), `type2_best_classification` (BL_HER, W_WVIR, RV_TAU), `mode_best_classification`, `multi_mode_best_classification`, `p_f`, `p1_o`, `p2_o`, `p3_o`, `int_average_g`, `int_average_bp`, `int_average_rp`, `int_average_grvs`, `average_rv`, `peak_to_peak_g` (and the other bands), `phi21_g`, `r21_g`, `phi31_g`, `r31_g`, `phi_rise`, `metallicity`, `metallicity_error`, `num_clean_epochs_g`, `lc_quality_flag_g`, `rv_quality_flag`, `uniformity_index_g`, `orbital_period`, `orbital_eccentricity`, `orbit_k`, `orbit_omega`, `orbit_tp`, `binarity_flag`. The G-band absorption is called `g_absorption` in the text (Sect. 5.11, p. 17) but is absent from the extracted Table A.3.

Counts (Table 6, Sect. 4.3, p. 9 and 11), flag `OK` plus `UNCERTAIN`: LMC 4965, SMC 4817, M31 685, M33 362, NGC 6822 59, All Sky 8421. In total 18 455 are `OK` and 854 `UNCERTAIN`, 754 of the latter in All Sky. There are 1095 multi-mode classical Cepheids, 451 of them found by the dedicated frequency analysis (Sect. 4.2, p. 9). Mean magnitudes are "consolidated" into the main source table for 12 092 (G, $G_{BP}$, $G_{RP}$), 3361 (G only) and 838 (radial velocity) stars (Sect. 2.8, p. 7). DR3 had about 15 000 Cepheids (Sect. 1, p. 2).

New in DR4: the NGC 6822 sub-region, a G-band absorption from a period–colour relation, a radial-velocity binarity module, photometric metallicities for DCEP_F and DCEP_1O, second-overtone relations for the Magellanic Clouds, quality indices and consolidated magnitudes (Sect. 2, p. 2–7). Average number of G epochs is 84; for M31, M33 and NGC 6822 it is 50, 57 and 41 (Sect. 5.1, p. 10–11).

## Method

- **Sub-regions.** Pulsators in the LMC, SMC, M31, M33 and NGC 6822 boxes (Table 1, p. 3) are treated as equidistant, using apparent G magnitudes and a uniform reddening. The All Sky region needs the Wesenheit magnitude and parallaxes (Sect. 2.1, p. 2; Sect. 3, p. 7).
- **Input.** Candidates from the supervised classification (low probability threshold 0.3, then selected between 0.99 and 0.90), with a spurious-signal cut `ripd` $< -0.7$; more than 7000 candidates were inspected visually. At least 12 G observations are required (Sect. 3, p. 7).
- **Absorption.** $(G_{BP}-G_{RP})_0^{MW} = (0.881\pm0.003) + (0.318\pm0.009)(\log P - 1.0)$ with $\sigma=0.063$ mag, $A_G = 2.00\,E(G_{BP}-G_{RP})$ and $E(B-V)=0.373\,A_G$ (Sect. 2.2, p. 3).
- **Binarity.** For radial-velocity series with more than 30 points, `binarity_flag` is set if the slope of the Fourier-model residuals has signal-to-noise above 3.5. Orbits are fitted jointly with the pulsation and kept only if $200\leq P_{orb}\leq 2000$ d, $0.015\leq e\leq 0.85$, $10\leq K\leq 20$ km s$^{-1}$ and $S/N_K\geq 3$ (Sect. 2.3, p. 3–5).
- **Metallicity.** Fourth-order polynomial in Fourier parameters for DCEP_F, linear for DCEP_1O (Sect. 2.4, p. 5).
- **Period–Wesenheit relations.** Galactic sample with RUWE $<1.4$ and zero-point-corrected parallaxes (Sect. 2.5, p. 5). Table 2 lists, for example, DCEP_F slope $-3.621\pm0.052$, zero point $-2.514\pm0.042$, rms 0.014 mag, 1892 stars; DCEP_1O slope $-3.678\pm0.035$, zero point $-3.110\pm0.018$, rms 0.019 mag, 1050 stars; T2CEP slope $-2.537\pm0.025$, zero point $-1.132\pm0.027$, rms 0.041 mag, 1530 stars. Second-overtone relations for the LMC and SMC are in Table 3 (p. 6), for example LMC PW slope $-3.487\pm0.043$, zero point $15.158\pm0.010$, rms 0.101 mag, 335 stars.
- **Classification.** Visual inspection of light curves, Fourier-parameter planes, PL/PW position and colour–magnitude loops: pulsators have loop slope angles of 60–65 degrees and wide areas, eclipsing binaries 80–90 degrees and near-zero area (Sect. 4.1, p. 8–9).

## Results and validation

- Against OGLE-IV: completeness 90.7 per cent (Milky Way), 96.0 per cent (LMC) and 94.9 per cent (SMC), with the misses concentrated in the Bulge and the Magellanic Cloud centres (Sect. 6.1.1, p. 18). For Galactic classical Cepheids, completeness is at least 96 per cent against Pietrukowicz et al. 2021, and the inventory exceeds 4200 (Sect. 6.1.2, p. 19).
- Confusion matrices for 12 574 matched sources give completeness above 97 per cent for the main DCEP sub-types (Sect. 6.1.3, p. 19).
- The classification was revised for 1523 stars, about 8 per cent; 1019 had their mode and 69 their T2CEP type changed (Sect. 4.3, p. 9).
- Mean radial velocities against `all_source_rvs`: robust dispersion 4.8 km s$^{-1}$ for 3743 stars, 3.1 km s$^{-1}$ for the 798 consolidated ones (Sect. 6.2, p. 19–20).
- 73 binary candidates: 46 from a radial-velocity trend and 27 with a full orbit; 30 are new (Sect. 6.4, p. 19–21).
- Photometric metallicity against spectroscopy: $[Fe/H]_{T26}=(1.367\pm0.141)[Fe/H]_{SOS}+(0.025\pm0.041)$, rms 0.293 dex (Sect. 6.3, p. 19).

## Caveats and usage advice

```text
The extremely reduced time available for the validation of this catalogue has made it necessary to subsequently revise the sample and refine the classification in type and modes. The automated SOS classification is not perfect (see Ripepi et al. 2023), so we publish here a revised classification introducing a column with flags "OK" and "UNCERTAIN" indicating objects for which we are or are not fully confident about the classification.
```

- `UNCERTAIN` objects are mostly in All Sky (754 of 854), because of poor parallaxes and confusion with RR Lyrae at 0.6–1 day; 364 stars are in both `vari_cepheid` and `vari_rrlyrae` (Sect. 4.3, p. 9).
- Light curves are well sampled if `uniformity_index_*` $>0.95$, and high quality if `lc_quality_flag_*` $>3$ (Sect. 2.7, p. 6). Use `eligibility_flag_rv` for reliable mean velocities (Sect. 6.2, p. 19).
- Model fallback: if `peak_to_peak_x` is NULL but `int_average_x` is not, only the mean and scatter are given (Sect. 2.9, p. 7).
- Orbits: when the eccentricity is small and poorly determined, the quoted $\omega$ and its uncertainty "lack physical significance" (Sect. 6.4, p. 19).
- In M31, M33 and NGC 6822 the $G_{BP}$ and $G_{RP}$ photometry is missing or unreliable at $G\sim20$–21, so no Wesenheit magnitudes are available (Sect. 4.1, p. 8–9).
- DR4 Wesenheit zero points are 0.10–0.23 mag brighter than in DR3 because of the parallax zero-point correction, so the relations must be used with corrected parallaxes (Sect. 2.5, p. 5).
- The official Gaia DR4 page gives 19 339 rows for `vari_cepheid`, so the table holds the initial classification, including the 30 non-Cepheids.

## Extragalactic relevance

- Cepheids in the Magellanic Clouds, M31, M33 and NGC 6822 are in dedicated sub-regions. M31 has 632 `OK` DCEPs and 11 RV Tauri stars, M33 has 337 DCEPs, and NGC 6822 has 46 DCEPs (Table 6, p. 11). Only the long-period, bright fundamental-mode DCEPs reach the Gaia limit in these galaxies (Sect. 5.3 and 5.6, p. 12 and 14).
- The All Sky sample holds 84 and 52 type II and anomalous Cepheids in globular clusters and dwarf spheroidals, 48 and 85 Cepheids in the LMC and SMC outside the boxes, and classical Cepheids in distant galaxies up to about 3.8 Mpc (Sect. 5.2, p. 11; Sect. 5.12, p. 17). Single DCEP_F stars are reported in NGC 2366 and NGC 2976 at 3.3 and 3.6 Mpc, "not detected before in the literature" (Sect. 5.12, p. 17).
- The paper derives no distances to external galaxies; Fig. 12 (p. 14) shows apparent-G PL relations only. Our inference: using these Cepheids for distances needs the user's own PL calibration and extinction treatment.

## Where to look in the paper

- Table 1 (p. 3): sub-region boundaries. Table 6 (p. 11): sample by type and region. Table 10 (p. 18): Cepheids in external systems (CDS only).
- Fig. 5 (p. 12): period–amplitude diagrams for six galaxies. Fig. 11–12 (p. 14): PW and PL relations. Fig. A.7–A.8: maps of M31, M33, NGC 6822 and seven nearby galaxies.
- Table A.3 (p. 29): archive column names.

## Errata and open questions

- It is unclear whether the archive `vari_cepheid` carries the `OK`/`UNCERTAIN` flag; the paper presents it in CDS Table 5 (Data availability, p. 21).
- The text uses `g_absorption`, which is missing from Table A.3 (Sect. 5.11, p. 17; p. 29).
- The Wesenheit functional form is "identical" to DR3 and not restated (Sect. 2.5, p. 5); the DR4 parallax zero point is a preliminary recipe (Lindegren et al., in prep.).
