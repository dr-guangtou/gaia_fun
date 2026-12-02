# Frémat et al. 2026: emission-line stars in the RVS and Apsis pipelines

| Item | Value |
| --- | --- |
| Citation | Frémat, Y., Marchal, O., Blomme, R., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4: Processing of emission-line stars by the RVS and Apsis pipelines |
| DOI | [10.1051/0004-6361/202663558](https://doi.org/10.1051/0004-6361/202663558) |
| Local copy | `aa63558-26.pdf`, 23 pages, accepted 2026-11-16 |
| Bibliography key | `fremat2026_emission_line_stars` |
| Topics | Emission-line stars, H-alpha, RVS, ESP-ELS, Wolf–Rayet stars |
| Used on | [Spectroscopy](../../core/spectroscopy.md), [Astrophysical parameters](../../core/astrophysical_parameters.md) |

## What the paper delivers

The paper presents the emission-line information in DR4 from two sources: a convolutional neural
network in the RVS pipeline that flags strong emission in epoch RVS spectra, and the ESP-ELS
module of Apsis, which works on BP/RP spectra (abstract, p. 1; Sect. 1, p. 2). The two find
complementary samples: 2132 sources in both, 10 033 only from RVS and 34 549 only from Apsis
(abstract, p. 1; Sect. 5.3, p. 9). The ESP-ELS sample is dominated by OBA emission-line stars and
the RVS sample has more cool and evolved objects (abstract, p. 1).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `ap_emission` | `classlabel_espels`, `flags_espels_classlabel`, `classlabel_espels_mode`, `classprob_espels_wcstar`, `_wnstar`, `_pne` (33 646 rows each); `classprob_espels_bestar`, `_ttauristar`, `_herbigstar`, `_dmestar` (33 213 rows each) | Table 1, p. 3 |
| `ap_xp` | `ew_espels_halpha` (nm), `ew_espels_halpha_uncertainty`, `ew_espels_halpha_model`, `ew_espels_halpha_flag` (always 0): 343 809 416 rows; `ew_espels_halpha_probability`: 343 965 514 rows | Table 1, p. 3 |
| `all_source_rvs` | `fraction_emission_lines`, 12 765 non-zero values | Table 1, p. 3 |
| `rvs_epoch_parameters_single` (datalink) | `emission_lines` (boolean, 95 167 true) and `els_probability` (three values per transit, 546 491 424 transits) | Table 1, p. 3 |

ESP-ELS classes are `beStar`, `HerbigStar`, `TTauri`, `RedDwarfEmStar` (active M dwarfs), `wC`,
`wN` and `PlanetaryNebula` (Sect. 3, p. 3). A post-operations run, published separately, adds 77 437
objects with 3035 flagged by ESP-ELS, because the original pre-selection based on DSC was too
restrictive (Sect. 4, p. 5). Our inference: the class-by-quality counts of Table 3 (p. 7) sum to
36 681, which equals 33 646 plus 3035 and also 2132 plus 34 549.

## Method

- RVS: a three-layer network with a dense layer, a sigmoid output and 20% dropout, trained on 564
  emission-line stars and 18 359 stars without emission. It is applied to CCD-strip spectra of
  sources with `external_apparent_grvs <= 13`, about 1.532 billion strips. A strip counts as
  emission above probability 0.5, and a transit needs at least two of three valid strips to set
  `emission_lines` true and `rv_validity_flag` false (Sect. 2–2.1, p. 2–3).
- If `fraction_emission_lines > 0.4`, all transit radial velocities and the source velocity are
  set invalid, and the mean spectrum is published in the solar barycentric frame (Sect. 2.2, p. 3).
- ESP-ELS measures the H-alpha pseudo-equivalent width on the internally calibrated RP spectrum
  between 647.0 and 669.4 nm,
  $\mathrm{pEW}(\mathrm{H}\alpha)=\sum_{k=i+1}^{j-1}(1-F_k/F_k^c)\,\Delta\lambda_k$, and the residual
  $R_\alpha=\mathrm{pEW}(\mathrm{H}\alpha)-\mathrm{pEW}(\mathrm{H}\alpha)_\mathrm{model}$, where the
  model comes from synthetic spectra at the GSP-Phot parameters. Negative values indicate
  emission (Sect. 3.1, p. 4).
- Five random-forest classifiers: two for spectral type, one for the probability that H-alpha is
  in emission, one for Wolf–Rayet stars and planetary nebulae, and one that assigns the labels
  Be, Herbig, T Tauri or active M dwarf using also GSP-Phot parameters (Sect. 3, p. 3;
  Sect. 3.3, p. 4–5). Training lists are in Table 2 (p. 6).

## Results and validation

- RVS precision, measured against SIMBAD types, is better than 85% when
  `fraction_emission_lines` exceeds 0.4 (Sect. 2.2, p. 3).
- A probability threshold of 0.90 for H-alpha emission corresponds to an internal precision of
  99% (Sect. 3.3, p. 5; Fig. 3). The detection limit is about $\mathrm{pEW}\lesssim-0.5$ nm for A,
  B and O stars and about $-1$ nm for cooler stars (Sect. 5.2, p. 9).
- Against the LAMOST DR11 index, $\texttt{halpha70}=3.16696\,\mathrm{pEW}+0.05374$ with
  $R^2=0.67$; the pEW is significantly underestimated and the uncertainties may be slightly
  underestimated (Z-score median 1.29) (Sect. 5.1, p. 7–8).
- For $G_\mathrm{RVS}\leq13$: 12 164 objects have at least one emission transit and 2607 have
  fraction above 0.4. After post-processing, 9561 sources have bit 3 of `rv_invalid_reason` set
  (Sect. 4.1, p. 5; Sect. 5.5, p. 12).
- ESP-ELS finds 533 Wolf–Rayet candidates (including 7 WC and 48 WN toward the LMC) and 45
  planetary-nebula candidates; 326 Wolf–Rayet candidates are shared with a reference list of
  1560 known stars, and 408 known stars with $G<18.3$ were missed (Sect. 5.3.2, p. 10–11).

## Caveats and usage advice

- The RVS network is easily fooled by carbon stars, so most of their detections are false
  positives; the paper counts 1419 carbon-star candidates in the RVS sample (Sect. 5.3.1, p. 9).
  The magnitude limit of 13 is set by growing numbers of spurious detections (Sect. 4.1, p. 5).
- The `HerbigStar` label is contaminated by long-period variables, mainly for
  `flags_espels_classlabel` of 2 or more (Sect. 5.3.2, p. 9–10). Only seven classes are modelled
  (Sect. 6, p. 12).
- $R_\alpha$ is reliable only for $T_\mathrm{eff}>5000$ K (Sect. 6, p. 12).
- Examples of queries from Appendix C (p. 23). The paper writes the schema as `dr4`; we replaced it
  with the archive schema `gaiadr4`:

```sql
SELECT COUNT (*) FROM gaiadr4.all_source_rvs AS rvs
INNER JOIN gaiadr4.ap_xp AS xp ON xp.source_id = rvs.source_id
LEFT JOIN gaiadr4.ap_emission AS em ON em.source_id = rvs.source_id
WHERE rvs.fraction_emission_lines > 0
AND xp.spectraltype_espels = 'AGBC'
AND xp.flags_espels_spectraltype = '0'
AND em.classlabel_espels IS NULL
```

## Extragalactic relevance

None stated in the paper. Our inference: the ESP-ELS pre-selection used the DSC output to skip
non-stellar objects, and about 23% of the 77 437 supplementary objects are non-stellar according to
SIMBAD (Sect. 4, p. 5), so some extragalactic sources may carry ESP-ELS output. The SIMBAD type
labels in Fig. 11 (p. 10) and Fig. A.7 (p. 20) include `QSO` and `AGN`, which the text does not
discuss.

## Where to look in the paper

- Table 1 (p. 3): products; Table 3 (p. 7): counts per class and quality flag.
- Fig. 3 (p. 5): precision against threshold; Fig. 7 (p. 8): comparison with LAMOST.
- Fig. 9 and 11 (p. 9–10): SIMBAD types per class; Fig. 12–13 (p. 11): candidate planetary-nebula and Wolf–Rayet spectra.

## Errata and open questions

- The archive schema prefix in the queries is `dr4`, while the DR4 schema is `gaiadr4`.
- The paper does not say how many `ap_emission` or H-alpha rows are extragalactic.
