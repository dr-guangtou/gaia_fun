# Bashi et al. 2026: line integral analysis of astrometric binaries

| Item | Value |
| --- | --- |
| Citation | Bashi, D., Mazeh, T., Faigler, S., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Spectroscopic characterisation of astrometric binaries via a line integral analysis of Gaia RVS spectra |
| DOI | [10.1051/0004-6361/202662769](https://doi.org/10.1051/0004-6361/202662769) |
| Local copy | `aa62769-26.pdf`, 11 pages, accepted 2026-11-17 |
| Bibliography key | `bashi2026_line_integral_binaries` |
| Topics | Astrometric binaries, systemic velocities, RV semi-amplitudes, dormant black holes |
| Used on | [Non-single stars](../../core/non_single_stars.md), [Spectroscopy](../../core/spectroscopy.md) |

## What the paper delivers

Gaia DR4 publishes more than 3.6 million astrometric binary solutions but no RV information for most
of them. The line integral analysis (LIA) fixes the astrometric orbit and fits only the RV
semi-amplitude $K_1$ and the systemic velocity $\gamma$ by maximising the cross-correlation function
(CCF) values along the predicted RV curve, so it works when single-epoch RVs are too noisy
(abstract, p. 1). The published table `rvs_two_body_orbit` has 638 966 sources; a conservative clean
sample has 527 511. Of these, 352 206 are astrometric-only binaries, 153 883 of them fainter than
$G_{RVS}=12.5$, more than three times the combined number of DR4 SB1 and AstroSpectroSB1 solutions in
that regime (abstract, p. 1; Sect. 6.1, p. 6). The method recovers the three known dormant black-hole
binaries (Sect. 7.1, p. 9).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `rvs_two_body_orbit` | 638 966 sources: `center_of_mass_velocity` ($\gamma$), `semi_amplitude_primary` ($K_{LIA}$) and its error, `center_of_mass_vel_semi_ampl_corr`, `max_line_integral` with uncertainty, `rv_nb_combined_transits`, and the adopted `period`, `t_periastron`, `eccentricity`, `arg_periastron`, `inclination` with uncertainties | Sect. 4, p. 5 |
| `all_source_rvs` | `radial_velocity_sys`, the systemic velocity; for a subset also promoted to `gaia_source.radial_velocity` (see `radial_velocity_origin`) | Sect. 4, p. 5; Sartoretti et al. 2026, Sect. 6.2.2, p. 18 |

The orbital elements in the table are medians and $1.4826\times$MAD of 1000 Monte Carlo draws from a
preliminary astrometric solution, not independent fits to the RVS data, and need not equal the final
NSS values (Sect. 2.2, p. 3; Sect. 4, p. 5). The CCFs are not published (Sect. 3.1, p. 3). The
selection is the NSS mode of STAMTA, candidate binaries from a preliminary NSS run observed with
$G_{RVS}\lesssim14$ (Sect. 4, p. 5). The LIA processed 1 463 751 sources, roughly 40% of the astrometric
binaries of the final catalogue (Sect. 3.1, p. 3). This product is new in DR4.

## Method

- **Line integral.** With $N$ epoch CCFs, $F(K_1,\gamma)=\frac{1}{N}\sum_i \mathrm{CCF}_i[V_i(K_1,\gamma)]$,
  where $V(t)=\gamma+K_1[\cos(\nu(t)+\omega)+e\cos\omega]$ (Eq. 1–2, Sect. 2.1, p. 2). The CCF is smoothed as
  $0.5\,\mathrm{CCF}(V)+0.25\,\mathrm{CCF}(V+4)+0.25\,\mathrm{CCF}(V-4)$, with velocities in km/s (Eq. 3, p. 3).
- **Search.** A grid of 160 signed log-spaced $K_1$ values with $|K_1|\le120$ km/s and 160 linear
  $\gamma$ values from −500 to +500 km/s gives the start; then 1000 orbit draws are each optimised
  with Nelder–Mead (Sect. 2.2, p. 3).
- **Uncertainty.** $\sigma_{K,LIA}=\sqrt{\sigma_{K_1,opt}^2+F(G_{RVS})^2}$ with
  $F(G_{RVS})=[0.13+9.0\exp(0.85\,(G_{RVS}-14))]/\sqrt{66/34}$ km/s, taken from the DR3 precision
  model of Katz et al. 2023 and rescaled from 34 to 66 months (Eq. 4–5, Sect. 2.3, p. 3).
- **Spectra.** CCD wavelength grids are corrected for the photocentre displacement predicted by the
  preliminary orbit (Sect. 3.1, p. 3).
- **Derived quantities.** $K_{astro}=2\pi a_{phot}\sin i/(P\sqrt{1-e^2})$ and the mass function
  $f(M)=P K_{LIA}^3(1-e^2)^{3/2}/(2\pi G)$, with $\tilde f(M)=f(M)/\sin^3 i$ (Eq. 6, 11, 12, p. 3, 8).

## Results and validation

- Internal quality cuts leave 826 655 sources with $K_{LIA}>1$ km/s, `max_line_integral` > 0.04,
  $K_{LIA}/\sigma_{K_{LIA}}>2$ and $T_{eff}<9000$ K. Consistency with $K_{astro}$ then defines the
  published 638 966 sources (Sect. 3.2, p. 4).
- Of 638 966 published sources, 587 249 have an accepted final NSS counterpart, 51 717 (8.1%) do not,
  and 59 646 of the matched ones fail the orbit consistency. This leaves 527 603, or 527 511 after
  removing 92 without an inclination uncertainty (Sect. 5, p. 5; Sect. 6.1, p. 6).
  The clean sample is 352 206 Orbital, 114 200 AstroSpectroSB1 and 61 105 SB1 solutions (Fig. 3, p. 6).
- Validation against 114 200 AstroSpectroSB1 and 43 434 orbit-consistent SB1 solutions: residuals are
  centred near zero. For $G_{RVS}>12.5$ the median $K_{LIA}-K_{ref}$ is about −0.94 km/s (SB1) and
  −0.38 km/s (AstroSpectroSB1), and the median $\gamma$ residual about −0.07 km/s. Normalised residual
  scatter is 0.52 and 0.37 (SB1, $K$ and $\gamma$) and 0.42 and 0.30 (AstroSpectroSB1), so the quoted
  uncertainties are conservative (Sect. 6.4, p. 7).
- The direct validation is "statistically well supported to approximately $G_{RVS}\simeq13$"; only 104
  validation sources are fainter than 13 and none fainter than 13.5. The 73 227 astrometric-only
  systems fainter than 13 are untested (Sect. 6.4, p. 7).
- The three dormant black holes are recovered (Table 2, p. 9): Gaia BH1 $K=61.10\pm10.02$ km/s
  (reference 66.7), BH2 $24.72\pm0.92$ (25.23), BH3 $56.59\pm0.51$ (56.58). The paper also selects 41
  dark high-$\tilde f(M)$ candidates (Table 1, p. 9).

## Caveats and usage advice

- The LIA used a preliminary NSS orbit run, so cross-match with the final `nss_two_body_orbit` by
  `source_id`, keep solution types `Orbital` or `AstroSpectroSB1`, and require
  $|P_{LIA}-P_{NSS}|/\sigma_{P,NSS}<3$ and $|e_{LIA}-e_{NSS}|/\sigma_{e,NSS}<3$ (Eq. 10, Sect. 5, p. 5).
  A machine-readable list of sources without an accepted counterpart is in the DR4 known-issues
  documentation (Sect. 6.1, p. 6).
- The sample is neither complete nor representative of the final binary sample, so raw counts must not
  give occurrence rates (Sect. 8, p. 10).
- Compact hierarchical triples can bias $K_{LIA}$ and $\gamma$, and multi-peaked CCFs are not classified
  (Sect. 3.2, p. 4–5).
- The published `semi_amplitude_primary_error` includes the empirical magnitude term and is deliberately
  conservative, a factor of about 2 above the NSS error (Sect. 6.4, p. 7).

```sql
-- Our construction, untested: published LIA rows with the final NSS orbit
SELECT l.source_id, l.center_of_mass_velocity, l.semi_amplitude_primary, l.max_line_integral
FROM gaiadr4.rvs_two_body_orbit AS l
JOIN gaiadr4.nss_two_body_orbit AS n USING (source_id)
WHERE n.solution_type IN ('Orbital', 'AstroSpectroSB1')
  AND l.max_line_integral > 0.04
```

The paper names only the solution-type values; the column name `solution_type` is from the DR4
data model (`records/dr4_datamodel_columns.csv`). The query was not run.

## Extragalactic relevance

None stated in the paper. Our inference: the $\gamma$ search window of −500 to +500 km/s and the
Galactic binary focus make the product irrelevant for extragalactic targets.

## Where to look in the paper

- Fig. 1 (p. 4): illustration of the method. Fig. 2 (p. 5): $K_{LIA}$ versus $K_{astro}$ before and after cuts.
- Fig. 3–4 (p. 6–7): $F_{max}$ and magnitude distributions. Fig. 5–6 (p. 7–8): residuals and uncertainty ratios.
- Table 1 (p. 9): 41 compact-object-like systems. Table 2 (p. 9): comparison for Gaia BH1–BH3.

## Errata and open questions

- The abstract says "over 500 000 sources", the clean sample is 527 511 and the table has 638 966.
- The column holding the final NSS solution type is not named in the paper (Sect. 5, p. 5); check the
  DR4 data model.
