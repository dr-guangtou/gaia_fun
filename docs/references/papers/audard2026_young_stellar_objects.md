# Audard et al. 2026: variability of young stellar objects

| Item | Value |
| --- | --- |
| Citation | Audard, M., Madarász, M., Roquette, J., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Characterising the variability of young stellar objects |
| DOI | [10.1051/0004-6361/202663227](https://doi.org/10.1051/0004-6361/202663227) |
| Local copy | `aa63227-26.pdf`, 19 pages, manuscript dated 2026-11-23 |
| Bibliography key | `audard2026_young_stellar_objects` |
| Topics | Young stellar objects, light-curve morphology, colour–magnitude slopes |
| Used on | [Variability](../../core/variability.md) |

## What the paper delivers

A specific object study of the YSO candidates selected by the supervised classification. One path measures periodicity, asymmetry, timescale, amplitude and morphological class from the G light curve; the other fits the slope in the G versus $G-G_{RP}$ plane for a sub-classification. The table `vari_yso` has 218 341 sources (abstract, p. 1).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `vari_yso` | 218 341 sources: `asymmetry_index_g`, `periodicity_index_g`, `periodicity_asymmetry_class_g`, `timescale_g`, `amplitude_g`, `slope_gvs_g_rp`, `slope_gvs_g_rp_error`, `colour_label` | Abstract, p. 1; Sect. 3, p. 3–5 |

Input: sources with Ovr best class `YSO` and `prob_yso` $>0.8$ (about 570 thousand from the one-versus-rest classifier); `vari_classifier_result` holds 369 411 sources with that best class, 218 305 of them in `vari_yso` (Sect. 2.1, p. 3–4). Morphological classes (Table 2, p. 8): P 4 465, EB 1 182, QPS 54 213, QPD 22 973, APD 17 413, B 36 037, S 40 305, L 31 287, 207 875 in total. Slope classes (Table 3, p. 9): SB 644, FA 2 410, I 8 547, CI 4 541, 16 142 in total. Timescales exist for 84 per cent of sources and G amplitudes span 0.02–5 mag (abstract, p. 1). This is the first dedicated YSO characterisation table; DR3 had only a pilot (Sect. 1, p. 2).

## Method

- Asymmetry $M=(\langle m_{10\%}\rangle-m_{50\%})/\sigma_m$ and periodicity $Q=(\sigma_r^2-\langle\sigma^2\rangle)/(\sigma_m^2-\langle\sigma^2\rangle)$ (Cody et al. 2014; Sect. 3.1.1, p. 3). Minimum epochs: 38 for $G<11$ and $G\geq12$, 54 for $11\leq G<12$ (Sect. 3.1.2, p. 3–4).
- Timescale from a generalised Lomb–Scargle periodogram (false-alarm probability 0.001), else a structure function (Sect. 3.1.3, p. 4).
- Slope labels need at least 20 binned points, a G amplitude above 0.1 mag and a Spearman correlation of at least 0.9 between $G_{RP}$ and G (Sect. 3.2.3, p. 5).

## Results and validation

- Quasi-periodic symmetric sources dominate at 26.1 per cent; intermediate slopes are 52.9 per cent of the labelled sample (abstract, p. 1).
- A SIMBAD cross-match gives 60 637 matches, mostly YSO-type, with contamination by ordinary stars and active stars (Sect. 4.1, p. 7). Sources are within 5 kpc and trace the known star-forming regions (Sect. 4.1, p. 6–7).

## Caveats and usage advice

```text
We suggest a threshold of R < 2, below which the Q index and the associated morphological class should be treated with caution.
```

- Here $R=\sigma_m^2/\langle\sigma^2\rangle\approx$ `std_dev_over_rms_err_mag_g_fov`$^2$ from `vari_summary`; $R\geq2$ keeps 147 737 sources, 80.9 per cent of those with $Q$ (Sect. 5.1.1 and 5.1.4, p. 11). 4390 sources have $Q<0$ (Sect. 5.1, p. 10).
- Quality filter used for `vari_yso`, verbatim (the data-model column is `phot_g_n_obs_common_xp`; the paper
  writes `phot_g_nobs_common_xp`): $|$`phot_g_corr_ipd`$|<0.41$ combined with either $|$`phot_g_corr_exf`$|<0.8$ and `phot_g_nobs_common_xp` $\geq10$, or `phot_g_nobs_common_xp` $<2$ (Sect. 3.3, p. 5). Parallax cut `parallax_over_error` $>5$ (Sect. 3.3, p. 6).
- Expect contamination (nearby M dwarfs, red clump) and missing YSOs (Sect. 4.1, p. 7; Sect. 4.3, p. 10). The classes describe light curves, not physical mechanisms (Sect. 1, p. 2).
- Scanning-law periods persist in the Lomb–Scargle timescales (Sect. 6, p. 13).

## Extragalactic relevance

None stated in the paper. It mentions only that YSO candidates can be confused with extragalactic populations (Sect. 1, p. 1).

## Where to look in the paper

- Tables 1–3 (p. 5, 8, 9): class definitions and counts. Fig. 1 (p. 6): colour–magnitude diagram. Fig. 4–5: $Q$/$M$ and amplitude–timescale distributions. Appendix A: example light curves.

## Errata and open questions

- The SIMBAD radius in Sect. 4.1 (p. 7) is garbled in the text as "100"; check the PDF.
- The pipeline code was frozen before the final production run, so the $Q$ limitation could not be fixed (Sect. 5.1, p. 10).
