# Palicio et al. 2026: the General Stellar Parametriser from Spectroscopy (GSP-Spec)

| Item | Value |
| --- | --- |
| Citation | Palicio, P. A., Recio-Blanco, A., de Laverny, P., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4: The General Stellar Parametriser from Spectroscopy (GSP-Spec) |
| DOI | [10.1051/0004-6361/202663310](https://doi.org/10.1051/0004-6361/202663310) |
| Local copy | `aa63310-26.pdf`, 24 pages |
| Bibliography key | `palicio2026_gsp_spec` |
| Topics | RVS spectroscopy, atmospheric parameters, chemical abundances |
| Used on | [Spectroscopy](../../core/spectroscopy.md), [Astrophysical parameters](../../core/astrophysical_parameters.md) |

## What the paper delivers

GSP-Spec derives $T_\mathrm{eff}$, $\log g$, global metallicity $[\mathrm{M/H}]$, $[\alpha/\mathrm{Fe}]$ and individual abundances from Gaia RVS spectra (847–874 nm, $R\approx 11\,500$) alone (Sect. 1, p. 1–2). In DR4 it analysed the stacked spectra of 35,450,353 sources, every spectrum with S/N above 5 (22,127,848 with 5 < S/N < 15 and 13,322,505 with S/N ≥ 15), against only S/N above 20 and 5.6 million sources in DR3 (Sect. 2.1, p. 2). It also parametrised about 188,000 epoch spectra of 8,475 Cepheids and RR Lyrae (Sect. 2.1, p. 2). Of the sources, 95% have 2 < G < 15.25 mag (abstract, p. 1). The paper is the reference for GSP-Spec products until DR5, expected no earlier than 2030 (Sect. 1, p. 2).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `ap_rvs` | Atmospheric parameters from stacked spectra, including $[\mathrm{Fe/H}]=[\mathrm{Fe/M}]+[\mathrm{M/H}]$ | Data availability, p. 12 |
| `ap_rvs_epoch` | Atmospheric parameters and abundances from epoch spectra | Data availability, p. 12 |
| `ap_chem` | Chemical abundances from combined spectra | Data availability, p. 12 |
| `gaia_source` | 1,287,066 GSP-Spec stars in the consolidated parameter set | Data availability, p. 12 |
| auxiliary ANN table | Neural-network parameters, uncalibrated; the main table is preferred. Table name not given | Sect. 2.1, p. 3; App. E, p. 20 |

Column names quoted in the paper: `logg_gspspec`, `logg_gspspec_calib`, `teff_gspspec`, `teff_gspspec_calib`, `mh_gspspec_calib` (Sect. 3.1, p. 4; App. D, p. 20), `flags_gspspec_ann` (App. E, p. 20). The flags form a string with zero-based positions (Table F.4, p. 23):

- Parameter flags 0–15: `vbroadT`, `vbroadG`, `vbroadM`, `vradT`, `vradG`, `vradM`, `fluxNoise`, `extrapol`, `negFlux`, `nanFlux`, `emission`, `nullFluxErr`, `validVbroad`, `variabilityFlag`, `Mflag`, `loggCalibFlag`.
- Abundance flags from position 16: for each element a pair `XUpLim` (even position) and `XUncer` (odd position), for 21 species up to `SmUpLim` and `SmUncer` at 56 and 57 (Table F.5, p. 23).

Counts and limits:

- Stars with at least one abundance: 3,267,383 (Sect. 4.1, p. 8). Quality samples: General (GS) 32,130,497, Medium (MQ) 9,503,176, High (HQ) 4,674,293 stars (Sect. 4.1, p. 6–7).
- The 21 species are N, Na, Mg, Al, Si, P, S, Cl, K, Ca, Ti, Cr, Fe I, Fe II, Ni, Sr, Zr, Ce, Nd, Sm, Hf; the eight new ones are Na, Al, P, Cl, K, Sr, Sm, Hf (abstract, p. 1; Sect. 2.3, p. 3–4). Minimum S/N per element ranges from 20 (Ca, Fe) to 50 (Si, S) (Table F.2, p. 21). No abundances for $T_\mathrm{eff}>8\,000$ K (Sect. 2.3, p. 4).
- Reference grid: 77,141 synthetic spectra with $2\,600\le T_\mathrm{eff}\le 14\,000$ K (Sect. 2.2, p. 3).

## Method

- The core algorithms (DEGAS, MATISSE, GAUGUIN) are those of DR3 (Sect. 2, p. 2). New in DR4: seven rotational-broadening grids A–G selected by S/N and CU6 `vbroad` (Table F.1, p. 20); an updated RVS line-spread function; exclusion of the Ca II triplet cores; hot-star spectra up to 14,000 K; new molecular line lists; convergence criteria for the normalisation loop and 100 instead of 50 noise realisations (Sect. 2.1–2.2, p. 2–3).
- Polynomial calibration of the atmospheric parameters against 907,158 stars in 39 literature catalogues, mostly APOGEE DR17 and GALAH DR4 (Sect. 3.1, p. 4):

```{math}
\Delta X=\sum_{n=0}^{5}\sum_{m=0}^{5} C_{n,m}\,t^{n}(\log g)^{m},\qquad t=T_\mathrm{eff}/5750\,\mathrm{K}
```

  The coefficients are in the technical note Palicio et al. 2026b, not in this paper. For $[\mathrm{M/H}]$ and $[\alpha/\mathrm{Fe}]$ they differ per `vbroad` interval; abundance calibrations use $T_\mathrm{eff}$ only (Sect. 3.1, p. 5).
- Astrometric $\log g$ for cool dwarfs: parallax and photometry refine bolometric corrections, with distances from the Bailer-Jones et al. 2018 posterior mode (Sect. 3.2, p. 5).
- Asteroseismic $\log g$ for giants and subgiants: $\Delta\log g_\mathrm{seis}\approx \mathbf{c}\cdot\mathbf{p}$ with coefficients from decision-tree partitions, trained on 288,198 stars with $\nu_\mathrm{max}$ from Kepler, K2 and TESS; mean absolute error 0.06 dex (Sect. 3.3, p. 5). A 5D Mahalanobis distance $D$ to the training centroid sets the sub-flag (App. C, p. 17).
- `loggCalibFlag`: 0 polynomial ($T_\mathrm{eff}>9\,000$ K), 1 astrometric, 2 asteroseismic with $D<5.13$, 3 with $5.13\le D<7.13$, 4 with $D\ge 7.13$; shares 1.38%, 66.03%, 14.12%, 8.02%, 10.46% (Sect. 5.1, p. 11; Table F.8, p. 24).

## Results and validation

- After calibration, median deviations from the literature are $|\Delta T_\mathrm{eff}|\approx 50$ K, $|\Delta\log g|\approx 0.12$ dex, $|\Delta[\mathrm{M/H}]|\approx\Delta[\alpha/\mathrm{Fe}]\approx 0.05$ dex, worse at high `vbroad` or low S/N (Sect. 6, p. 11).
- Against APOKASC-3 asteroseismic $\log g$ the offset improves from −0.22 to −0.03 dex; against GALAH the mean $T_\mathrm{eff}$ offset above 6000 K is −15 K; $[\mathrm{M/H}]$ offsets are 0.02–0.04 dex (App. B, p. 17).
- Precision improves over DR3 by a factor of about 2 for $T_\mathrm{eff}$, $\log g$, $[\mathrm{M/H}]$ and about 3 for $[\alpha/\mathrm{Fe}]$ (Sect. 6, p. 12).
- The phase spiral is seen to be more metal-rich by up to about 0.05 dex (App. A.1, p. 16); a massive-star sample of 137,000 stars traces spiral arms (App. A.2, p. 16–17).
- Epoch data for the Cepheid DT Cyg follow the pulsation; its mean $[\mathrm{M/H}]=0.19\pm 0.02$ dex (Sect. 4.2, p. 8–9).

## Caveats and usage advice

The recommended starting selection (Sect. 5.3, p. 11):

> "we recommend starting with a preliminary selection of stars whose first 12 parameter flags are zero (i.e. flags from 0 to 11 in Table F.4). This would reduce the sample from ~35.8 to ~3.2 million stars (9% of the full GSP-Spec catalogue)."

- "calibration is always required"; check the `loggCalibFlag` method before interpreting calibrated $\log g$ (Sect. 5.3, p. 11).
- For abundances, start with `XUpLim` and `XUncer` at most 1; calibrated abundances are a first guess; take particular care for $Z>38$ (Sect. 5.3, p. 11).
- The General sample (calibrated values; Eq. D.1, p. 17; ADQL on p. 20):

```sql
select source_id from gaiadr4.ap_rvs
where (mh_gspspec_calib<=0.75) AND
((logg_gspspec_calib>=3.6) OR
(teff_gspspec_calib>=4150) OR
((logg_gspspec_calib<= 2.4) AND
(teff_gspspec_calib>=3800 )))
```

- MQ adds, among others, $T_\mathrm{eff,Cal}>3\,500$ K, $0<\log g_\mathrm{Cal}<5$, errors below 375 K, 0.5 and 0.25, `vradT`, `vradG`, `vradM` < 2, `fluxNoise` < 4, `extrapol` < 3, `Mflag` < 3 (Eq. D.2, p. 17, 20). HQ requires the `vbroad` and `vrad` flags and `fluxNoise` equal to 0, `NegFlux`, `nanFlux`, `emission`, `nullFluxErr` equal to 0 (Eq. D.3, p. 20).
- Cool M stars: TiO absorption below about 4000 K makes normalisation degenerate, and a dedicated cool-giant pipeline is not used in DR4 (Sect. 2.1, p. 2). `Mflag` is 0 for maximum normalised flux below 1.2 and 3 for 1.6 or more (Table F.7, p. 24).
- `extrapol` flag 0 means $T_\mathrm{eff}\in[3500,12000]$ K, $\log g\in[1.0,4.75]$, $[\mathrm{M/H}]\in[-3.0,0.75]$ and $|[\alpha/\mathrm{Fe}]-[\alpha/\mathrm{Fe}]_\mathrm{MW}|\le 0.35$ dex; 62.354% of sources (Table F.6, p. 24).
- The abundance grids have no rotational broadening, so abundances are unreliable at high `vbroad` (Sect. 2.2, p. 3).
- Metal-poor and distant stars are mostly lost in MQ and HQ because of low S/N (Sect. 4.1, p. 7). The scanning law causes arc-shaped supersolar $[\alpha/\mathrm{Fe}]$ features near the ecliptic poles with no astronomical origin (Sect. 4.1, p. 8).
- ANN parameters at $T_\mathrm{eff}>7\,000$ K show a training-set artefact in $\log g$ (App. E, p. 20).

## Extragalactic relevance

The paper states that "some stars in the Magellanic Clouds" are parametrised and visible in the sky map, and that only "a small fraction of Magellanic Cloud sources" were analysed (Sect. 4.1, p. 6; Sect. 6, p. 11). In the GS $[\mathrm{M/H}]$ map the Clouds appear as metal-poor structures, but their low S/N excludes them from MQ and HQ (Sect. 4.1, p. 8). The paper gives no Magellanic Cloud counts, no Local Group dwarf galaxies and no extragalactic validation. Our inference: with 95% of sources at G < 15.25, only the brightest Cloud giants can have GSP-Spec parameters.

## Where to look in the paper

- Fig. 2–3 (p. 5–6): Kiel diagrams for the astrometric and asteroseismic calibrations.
- Fig. 4 (p. 6): sky map; Fig. 6–8 (p. 7–9): Kiel, metallicity distribution and chemical maps by quality sample.
- Fig. 9 (p. 9): abundance counts per element and flag; Fig. 10–11 (p. 9–10): epoch parameters of Cepheids and RR Lyrae.
- Fig. B.1–B.2 (p. 18–19): literature comparison.
- Tables F.1–F.9 (p. 20–24): broadening grids, minimum S/N, flags, `extrapol`, `Mflag`, `loggCalibFlag`, flag coefficients.

## Errata and open questions

- The source count is given as 35,450,353 (Sect. 2.1, p. 3), "almost 35.75 million" (Sect. 4.1, p. 6), "more than 35.7 million" (Sect. 6, p. 11) and "~35.8 million" (Sect. 5.3, p. 11).
- Results span about 3,000–16,000 K (Sect. 4.1, p. 7), while the grid ends at 14,000 K (Sect. 2.2, p. 3).
- The archive column holding the flag string, the abundance column names in `ap_chem` and the ANN table name are not given. Check DR4 documentation Sect. 25.4.
- The direction of the $\log g=3.5$ comparison that selects the astrometric calibration is ambiguous in the text (Sect. 5.1, p. 11).
- The text extraction prints "not equal" as a comma; the PDF reads `flags_gspspec_ann` ≠ 9 (App. E, p. 20).
