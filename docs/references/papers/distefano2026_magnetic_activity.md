# Distefano et al. 2026: census of stellar magnetic activity

| Item | Value |
| --- | --- |
| Citation | Distefano, E., Lanzafame, A. C., Lanza, A. F., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. A galactic census of stellar magnetic activity |
| DOI | [10.1051/0004-6361/202663209](https://doi.org/10.1051/0004-6361/202663209) |
| Local copy | `aa63209-26.pdf`, 26 pages, accepted 2026-11-10 |
| Bibliography key | `distefano2026_magnetic_activity` |
| Topics | Stellar rotation, magnetic cycles, flares, spurious periods |
| Used on | [Variability](../../core/variability.md) |

## What the paper delivers

An upgraded rotational-modulation pipeline applied to the G, $G_{BP}$ and $G_{RP}$ field-of-view photometry and to radial-velocity series. The catalogue has 18 295 881 sources with 17 018 280 photometric rotation periods, 3 118 934 candidate magnetic activity cycles, 89 355 flaring stars and 52 840 radial-velocity periods; one source can fall in several categories (abstract, p. 1; Sect. 5, p. 19).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `vari_rotation_modulation` | Rotation, cycle and radial-velocity periods, activity indices, colour–brightness correlation arrays, quality flags | Sect. 1, p. 2; Sect. 5, p. 19 |
| `vari_flaring_star` | Flare amplitudes in three bands and a flag naming the quiet-state model | Sect. 2.6, p. 7 |

The rotation sample has three tiers. Gold (7 465 988) recovers the period in at least two 140 d segments, Silver (3 988 413) in one segment, and the published Bronze (5 563 879, from 10 815 582) only in the full series. There is no explicit tier flag; the tiers can be rebuilt from the parameters (Sect. 2.3, p. 4). Columns quoted include `cycle_period`, `cycle_period_error`, `cycle_period_fap`, `segments_color_mag_slope`, `segments_correlation_coefficient` and `minchi` (Sect. 2.5–2.8, p. 5–7; App. B, p. 25).

New in DR4: cycles, flares and radial-velocity periods, 140 d segments (120 d in DR3), a relaxed sampling requirement for faint-segment-poor sources with $G<17.6$ and $N_{obs}>30$, and a minimum phase coverage of 55 per cent (Sect. 2.1–2.2, p. 3–4).

## Method

- Targets lie in a colour–absolute-magnitude region of solar-like stars, extended to pre-main-sequence stars (Sect. 2.1, p. 3).
- Lomb–Scargle search over $0.28<P_{rot}\leq60$ d, with false-alarm probability limits of 0.025 (period seen in several segments) and $10^{-4}$ (single segment) (Sect. 2.2, p. 4).
- Cycles: generalised Lomb–Scargle on the full G series between 200 d and $0.75\,T$, false-alarm probability below $10^{-4}$; the DR4 series span 1866 d (Sect. 2.8, p. 7).
- Activity index $A_{perc,X}=m_{95th,X}-m_{5th,X}$ and fitted amplitude $A_{fit,X}=2\sqrt{c_{sin,X}^2+c_{cos,X}^2}$ (Sect. 2.5, p. 5).

## Results and validation

- Detection efficiency is more than an order of magnitude above DR2 and DR3 over much of the parameter space (Sect. 3.1, p. 8).
- Agreement with literature rotation periods (direct, half or double) is about 69, 56 and 50 per cent for Gold, Silver and Bronze (Sect. 3.3, p. 10).
- Cycle periods: no statistically significant agreement with Kepler, ZTF or ASAS-SN in permutation tests (p-values 0.574, 0.790, 0.191) (Sect. 3.4, p. 11).
- Flares: 831 stars in common with TESS flare catalogues and six flares seen by both (Table 1, Sect. 3.6, p. 12–13).

## Caveats and usage advice

- Scanning-law periods near 30.9, 41.5 and 53.7 d contaminate the Bronze tier. It was cleaned with $|corr_{ipd}|<0.42$, where $corr_{ipd}$ is `phot_g_corr_ipd` in `spurious_signal` (Sect. 2.4, p. 4–5).
- Eclipsing binaries are the main contaminant. Cuts that best separate rotators from eclipsing binaries are Abbe $<0.74$ (area under the curve 0.94), skewness $<0.48$, and `minchi` $<5.37$ for Gold and Silver (App. B.2, Table B.1, p. 25). The thresholds are not universal (App. B.2, p. 25).
- The reference sample for the period–amplitude diagram uses Gold and Silver, $13.3<G<15.5$, Abbe $<0.74$, $\chi_{min}<5.37$, and $|corr_{ipd}|\leq0.7$ and $|corr_{exf}|\leq0.7$ (Sect. 4.1, p. 13).
- Flare amplitudes are lower limits because of the sparse sampling (Sect. 2.6, p. 7).
- Archive epoch photometry is not preprocessed like the pipeline input, so reproducing the results needs the same operators (Data availability, p. 20–21).
- The official Gaia DR4 page warns that 16.2 per cent of `VARIABLE` sources have dominant periods at scanning-law frequencies and that a low false-alarm probability gives no protection; use `spurious_signal`.

## Extragalactic relevance

None stated in the paper. Our inference: the scanning-law periods and the `phot_g_corr_ipd` cut are the same spurious-variability tools needed for extragalactic samples.

## Where to look in the paper

- Fig. 1 (p. 5): period distributions with scanning-law peaks. Fig. 5 (p. 9): efficiency in DR2, DR3 and DR4. Fig. 8 (p. 10): agreement with the literature. Table B.1 (p. 25): contamination diagnostics. A companion GitHub repository holds example queries (Data availability, p. 21).

## Errata and open questions

- The paper writes the tables `vari_flaring_stars` and `spurious_signals` in places; the official names are `vari_flaring_star` and `spurious_signal`.
- The 1866 d span differs from the 2005.5 d quoted in `gavras2026_variability_detection` (Sect. 1, p. 2 there).
