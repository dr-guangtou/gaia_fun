# Sahlmann et al. 2026: astrometric orbits for exoplanet discovery

| Item | Value |
| --- | --- |
| Citation | Sahlmann, J., Delisle, J.-B., Holl, B., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Astrometric orbit determination for exoplanet discovery |
| DOI | [10.1051/0004-6361/202663254](https://doi.org/10.1051/0004-6361/202663254) |
| Local copy | `aa63254-26.pdf`, 20 pages, accepted 2026-11-07 |
| Bibliography key | `sahlmann2026_astrometric_exoplanets` |
| Topics | Non-single stars, astrometric orbits, exoplanets, scan-angle systematics |
| Used on | [Non-single stars](../../core/non_single_stars.md) |

## What the paper delivers

The paper describes the Gaia DR4 "exoplanet pipeline", which fits astrometric orbit models to the
epoch astrometry of nearby stars. It processed the first 66 months of data for 5 798 902 sources,
mostly within about 200 pc, and published 150 830 orbit solutions for 150 059 unique sources in
four archive tables (abstract, p. 1; Sect. 2.1, p. 2; Sect. 5, p. 8). Most solutions are
single-Keplerian orbits. The pipeline also provides the only DR4 astrometric solutions for
unresolved triples, namely a Keplerian combined with an acceleration or jerk term, or two
Keplerians (abstract, p. 1; Sect. 7, p. 12). About 1% of the solutions have small mass functions
compatible with exoplanets (abstract, p. 1). The authors stress that the catalogue is not a clean or
complete planet census and expect the community to re-analyse the public `epoch_astrometry`
(Sect. 6.1, p. 11).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `nss_two_body_orbit` | 132 616 solutions of type `OrbitalAlternative` (single Keplerian), original run; the table also holds solutions from other pipelines | Sect. 4.4, p. 7; Table 2, p. 8 |
| `nss_multiple_orbits` | 8 680 `OrbitalAlternativeAcceleration`, 4 073 `OrbitalAlternativeJerk`, 1 065 `OrbitalAlternativeMultiple` (two Keplerians), original run | Table 2, p. 8 |
| `nss_two_body_orbit_supp` | 3 243 `OrbitalAlternative` from the supplementary run (very bright stars) | Table 2, p. 8 |
| `nss_multiple_orbits_supp` | 732 Acceleration, 384 Jerk, 37 Multiple, supplementary run | Table 2, p. 8 |

- 771 sources have two independent solutions of different `solution_type`, one from each run
  (Sect. 5, p. 8). A supplementary solution is published only if the original table has no solution of
  the same `solution_type` for that source (Sect. 4.4, p. 7).
- The supplementary run exists because an error in the observation filter removed essentially all
  observations of stars with G < 5.7, so about 3400 stars had no orbit in the original run
  (Sect. 2.2.3, p. 3).
- Fields for `OrbitalAlternative` (Table A.2, p. 19): `solution_id`, `source_id`, `solution_type`,
  `bit_index`, `significance`, `bic`, `flags`, `correlations`, `astrometric_n_obs_al`,
  `astrometric_n_good_obs_al`, `ra`, `dec`, `parallax`, `pmra`, `pmdec` (each with `_error`),
  `period`, `t_periastron`, `eccentricity`, `inclination`, `arg_periastron`,
  `pos_ascending_node`, `semi_major_axis`, `a_thiele_innes`, `b_thiele_innes`, `f_thiele_innes`,
  `g_thiele_innes` (each with `_error`), `astrometric_jitter`, `astrometric_jitter_error`,
  `rv_used`, `rv_used_in_astrometry`. The reference epoch is J2017.5.
- `bit_index` is 262143 for `OrbitalAlternative` and tells how to read the correlation matrix. A
  `flags` value of 1099511627776 (bit index 40) means infinite variances were replaced by a large
  fixed value. `rv_used_in_astrometry` takes the values 0, 1 or 3 and says whether perspective
  acceleration was corrected (Table A.2 notes, p. 19).
- Both Thiele–Innes and Campbell elements are given. "Depending on which parameter set is used ... the
  non-applicable part of the correlation matrix should be discarded with the help of the `bit_index`
  field" (Sect. 4.4, p. 7).
- Which CCD measurements were used can be reconstructed from `al_ccd_used` in the `nss_epoch_flags`
  product, available through DataLink (Sect. 2.2.1, p. 3).
- Official archive row counts (not from this paper, from the Gaia DR4 website, 2026-12-02):
  `nss_two_body_orbit` 5,901,111; `nss_acceleration_astro` 3,365,947; `nss_multiple_orbits` 16,681;
  `nss_resolved_pair` 22,829,105; `nss_masses` 4,323,300.
- Known issue on the Gaia website (not from this paper): about 3 million sources whose `gaia_source`
  astrometry comes from NSS solutions (all 2,995,624 `JerkColour`, 539,790 `OrbitalPoorlyConstrained`, 1,108
  `AstroSpectroSB2`) have no parallax or proper motion in `gaia_source`; take them from the NSS tables.

## Method

- **Input.** A volume-limited sample within about 200 pc from a parallax criterion on the DR4 core
  solution (the symbols are garbled in our text extraction; Our inference: $\varpi+\sigma_\varpi>5$ mas),
  plus about 20 000 sources processed for DR3, including known exoplanet hosts at any distance
  (Sect. 2.1, p. 2).
- **Pre-processing.** SkyMapper measurements are discarded and only `ccd_proc_flags` 0 and 8192 are kept.
  A transit needs at least five valid CCD measurements, and measurements deviating by more than
  $3\sigma_{\mathrm{MAD}}$ are rejected. The CCD measurements of a field-of-view passage are combined into
  one weighted mean, reducing the data volume by about one order of magnitude (Sect. 2.2.1, p. 3).
  Perspective acceleration is corrected for $\varpi>5$ mas when an RV exists (Sect. 2.2.2, p. 3).
- **Models.** 21 models named `K{0,1,2}A{0,2,3}H{0,3,5}` (Keplerians, acceleration or jerk, scan-angle
  harmonics), each with a jitter term (Table 1, p. 5). Only four are exported: `OrbitalAlternative`
  (13 parameters), `OrbitalAlternativeAcceleration` (15), `OrbitalAlternativeJerk` (17) and
  `OrbitalAlternativeMultiple` (20) (Table A.1, p. 15).
- **Single-source model.**

```{math}
w_{ss} = (\Delta\alpha^* + \mu_{\alpha^*} t)\sin\psi + (\Delta\delta + \mu_\delta t)\cos\psi + \varpi f_\varpi
```

  (Eq. 1, Sect. 3.1.1, p. 3). A Keplerian adds $(B X + G Y)\sin\psi + (A X + F Y)\cos\psi$ with
  Thiele–Innes coefficients (Eq. 11, p. 4).
- **Search.** A linear periodogram on circular orbits covers 1 to 50 000 d in 50 000 equidistant
  frequency steps, with an analytic false-alarm probability (Baluev 2008). Further models are fitted
  only if the FAP of the highest peak is below 0.5. A model needs at least $N_{\mathrm{param}}+2$
  visibility periods (Sect. 3.3, p. 5; Sect. 3.5, p. 5–6).
- **Selection.** Models are ranked by the BIC. A two-Keplerian model is accepted only if it beats the best
  other model by at least 20 in BIC. Non-Keplerian best models are suppressed. This left 1 959 283
  Keplerian candidates before filtering (Sect. 4.1, p. 6–7).
- **Mass function.** $f_{m,j}=365.252\,a_{0,j}^3/(P_j^2\varpi^3)$ in solar masses, with $a_0$ in mas and
  $P$ in days (Eq. 21, p. 7).

## Results and validation

- Cosine of the inclination: after filtering, orbits with P > 10 d follow the isotropic expectation
  modified by Gaia's sensitivity, except for the face-on region. Orbits with P < 10 d are not distributed as
  expected, so contamination is much larger there (Sect. 5.1.1, p. 8–9; Fig. 4).
- 12 405 sources have both an `OrbitalAlternative` and an `SB1` solution. For the 10 531 of them with
  significance > 10, the periods show "generally excellent agreement" (Sect. 5.1.3, p. 9). About 84 000 sources
  also have an `Orbital` or `OrbitalPoorlyConstrained` solution from the unresolved binary pipeline
  (Sect. 5.1.2, p. 9).
- For 60 `OrbitalAlternativeMultiple` systems with a spectroscopic `SB1SB1` solution, both periods agree
  remarkably well (Sect. 5.1.4, p. 9).
- Matching the NASA Exoplanet Archive (queried 19 September 2025) with the Gaia period within its
  uncertainty gives 36 unique systems (Sect. 5.1.5, p. 9). For $\beta$ Pic, Gaia gives
  $P_1=1313\pm54$ d and $a_{0,1}=0.77\pm0.14$ mas, consistent with planet c (Sect. 6.4, p. 12).
- `OrbitalAlternative` solutions span G of about 2.2 to 20.8 and $a_0$ of 0.025 to 600 mas. 8287 have
  $a_0<0.1$ mas (Sect. 5.2, p. 9).
- With $f_{m,1}<10^{-6}\,M_\odot$ there are 1293 candidate exoplanet systems, corresponding to dark
  companions of 16.7, 10.5 and 6.7 $M_{\mathrm{Jup}}$ for 2, 1 and 0.5 $M_\odot$ hosts. 74% have
  $\Delta\chi^2>100$ and about 17% have $\Delta\mathrm{BIC}<19$ (Sect. 5.2–5.3, p. 9–11). The pipeline's
  contribution to the forecast of 7500 ± 2100 giant planets by Lammers & Winn (2026) is therefore "much
  smaller than 7500" (Sect. 6.3, p. 12).
- The four false-positive solutions published in DR3 (three exoplanet candidates and one binary) do not
  appear in DR4, and the DR4 epoch astrometry shows no periodicity for them (Sect. 5.4, p. 11).

## Caveats and usage advice

The published solutions passed these filters for a single Keplerian (Sect. 4.2, p. 7):

```text
parallax / parallax_error > 2
a0,1 / sigma_a0,1 > 0.5
|1/P1 - 1/P_K1A*H3,best| < 0.0015 day^-1
f_m,1 < 0.5 Msun
BIC(K0A*H*) - BIC1 > 0
```

Two-Keplerian solutions also need $a_{0,2}/\sigma_{a_{0,2}}>0.5$, $\Delta\nu_{2,\mathrm{best}}<0.0015$
d$^{-1}$, $f_{m,2}<0.5\,M_\odot$ and $\Delta\mathrm{BIC}_{K1}>0$ (Sect. 4.4, p. 7).

- The pipeline discarded data taken before 29 November 2014 (about 127 days, about 6% of the span) by
  mistake. The authors "recommend that users disregard this filter" and use the full time span
  (Sect. 2.2.1, p. 3).
- The frequency-difference filter needs the `K1A3H3` model, hence at least 21 visibility periods. 300
  solutions that passed all other filters were dropped, so the catalogue is incomplete. Examples are
  HD 59380, HD 169830 and HD 9770, and the source identifiers are in Table A.3 (Sect. 4.3, p. 7).
- Contamination with spurious solutions is significant for P < 10 d (Sect. 6.1, p. 11). Scan-angle
  signals typically appear at P below about 100 d (Sect. 4.2, p. 7).
- The filters removed genuine orbits to an extent "not fully characterised". Occurrence-rate studies need
  injection-and-recovery tests (Sect. 6.1, p. 11).
- The pipeline does not use TUWE and fits its own jitter (Sect. 3.3.1, p. 5). The calibration model is
  unavailable for G < 3, which lowers the quoted uncertainties for these stars (Sect. 5.2, p. 9).
- Not covered: sources beyond 200 pc, periods below 1 d or above 50 000 d (Sect. 6.2, p. 11–12).
- Scan-angle effects can be checked with the table `gaiadr4.spurious_signal` (footnote 9, p. 11).
- Join the four tables on `source_id` and `solution_type`; the same source can appear in both runs
  (Sect. 5, p. 8).

## Extragalactic relevance

None stated in the paper. Our inference: the input sample is nearby stars plus about 20 000 DR3 hosts,
so extragalactic sources are essentially absent from these tables. The paper does show how
partially resolved binaries imprint scan-angle-locked signals that mimic orbits (Sect. 3.1.4, p. 4;
Sect. 6.1, p. 11), a mechanism that may also affect marginally resolved extended sources.

## Where to look in the paper

- Table 1 (p. 5): the 21 models. Fig. A.1 (p. 15): model-evaluation and filter flow chart.
- Fig. 1 (p. 7): effect of the filters. Fig. 4 (p. 9): $\cos i$ validation.
- Fig. 5 (p. 10): $a_0$ versus G. Figs. 7–8 (p. 10–11): $\Delta\chi^2$ and $\Delta$BIC versus S/N.
- Table A.2 (p. 19): field list. Table A.3 (p. 20): sources lost to the frequency filter.
- Figs. A.9–A.11 (p. 17–18): example orbits (Gaia-4, $\beta$ Pic, PDS 70).

## Errata and open questions

- Sect. 4.4 (p. 7) says `nss_multiple_orbits` holds exoplanet-pipeline results only, but Sect. 5.1.4
  (p. 9) refers to `SB1SB1` solutions in that table. Check the DR4 data model.
- The input parallax criterion is garbled in the text extraction (Sect. 2.1, p. 2).
- Several related papers are cited as "in prep." (Arenou et al., Dsilva et al., Pinamonti et al.).
