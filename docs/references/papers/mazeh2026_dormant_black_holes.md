# Gaia Collaboration, Mazeh et al. 2026: dormant black holes in binaries

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Mazeh, T., Panuzzo, P., Holl, B., El-Badry, K., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Dormant black holes discovered in binaries |
| DOI | [10.1051/0004-6361/202662927](https://doi.org/10.1051/0004-6361/202662927) |
| Local copy | `aa62927-26.pdf`, 22 pages, accepted 2026-11-14 |
| Bibliography key | `mazeh2026_dormant_black_holes` |
| Topics | Non-single stars, black holes, astrometric and spectroscopic binaries |
| Used on | [Non-single stars](../../core/non_single_stars.md) |

## What the paper delivers

The authors searched the DR4 two-body orbit solutions for binaries whose unseen companion has a minimum mass
above about 5 $M_\odot$ and above twice the mass of the luminous star, and rejected spurious orbits and
likely hierarchical triples. The result is 26 "solid" dormant black-hole binaries, 23 of them previously
unknown (the known ones are Gaia BH1, BH2 and BH3), published in the archive table
`gaiadr4.bh_two_body_orbit` with 126 entries in total (abstract, p. 1; Sect. 3, p. 5). The authors
call the list candidates and encourage independent re-analysis and follow-up (Sect. 1, p. 2).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `gaiadr4.bh_two_body_orbit` | All 126 candidates: solid, uncertain, refuted or unreliable | Sect. 3, p. 5; Appendix C, p. 20 |
| `nss_two_body_orbit`, `nss_two_body_orbit_supp` | Input orbits of types `Orbital`, `SB1`, `AstroSpectroSB1` | Sect. 2, p. 2 |
| `nss_masses` | Component masses used for $M_1$ (`combination_method` `SB1_M1` or `ORBITAL_SB1_M1` for SB1) | Sect. 2.1–2.2, p. 3 |

- Columns of `bh_two_body_orbit` (Appendix C, p. 20): the Gaia `source_id`; an object number
  `Gaia-BHOI-nnnn`; `gaiaBlackHoleName` (for example Gaia BH1) for solid candidates; `confidence_level`
  (1 solid, 2 uncertain, 3 refuted or unreliable); `refute_reason`; orbital parameters in the format of
  `nss_two_body_orbit`; `special_solution_flag` for improved orbits computed in this paper;
  `mass_function_astro`; `mass_function_spectro`; and `m1ref`, `m2ref` giving the origin of the masses.
  Some columns are copied from other tables (G, $G_{BP}-G_{RP}$, $A_G$, parallax bias).
- Search outcome (Sect. 2.1–2.3, p. 3–4). Astrometric `Orbital` solutions with $f_{M,a}>2\,M_\odot$: 103
  sources, giving 60 unreliable, 5 eclipsing or refuted, 17 uncertain and 19 solid (plus Gaia BH1 and BH2).
  `SB1`: 356 545 solutions, reduced to 96 380 by the cuts below, then to 8 and finally 1 solid (Gaia BH4).
  `AstroSpectroSB1`: 14 solutions (plus one in `_supp`) with $f_{M,a}>2\,M_\odot$, giving 3 solid plus Gaia BH3.
- The 26 solid systems (Table 1, p. 7) are 21 of type `Orbital`, 4 `AstroSpectroSB1` (BH3, BH12, BH15,
  BH26) and 1 `SB1` (BH4); BH2 is listed as both `Orbital` and `SB1`. Examples:

| Name | Gaia DR4 `source_id` | P [d] | M2 [solar masses] |
| --- | --- | --- | --- |
| BH1 | 4373465352415301632 | 185.425 | 8.69 |
| BH3 | 4318465066420528000 | 4399.63 | 31.11 |
| BH4 | 6081751760764752640 | 1.877802 | 8.89 |
| BH15 | 4144158418573343744 | 2620.7 | 37.4 |
| BH21 (white dwarf host) | 4967649197068254080 | 172.78 | 10.24 |

- Orbits were recomputed by joint fits of epoch astrometry and RVs for BH1, BH2, BH3, BH4, BH15 and BH17
  (Sect. 2.4, p. 4). Ground-based verification used 82 spectra of 15 sources from FEROS, HERMES and SOPHIE
  (Sect. 2.5, p. 4).
- New in DR4: the epoch data are public, and the data set roughly doubles the number of observations and the
  time baseline relative to DR3 (Sect. 1, p. 1–2).

## Method

- Astrometric mass function, with parallax corrected for the bias in `tentative_parallax_bias`:
  $f_{M,a}=(a_0/\varpi_{\mathrm{corr}})^3P^{-2}$, $P$ in years (Eq. 1, p. 3). Uncertainties come from Monte Carlo
  sampling with 7 $\mu$as extra parallax noise (Sect. 2.1, p. 3). $M_2$ is recomputed with Eq. 15 of
  Halbwachs et al. (2023).
- Reliability tests (Sect. 2.1, p. 3; Appendix A): `spurious_signal.astro_scanangle_ampl35_over_error > 5`
  together with $P<1$ yr; a bootstrap over transits (500 resamples; reliable if the 16th and 84th percentiles
  of $a_0$ and $P$ lie within 3.5 sigma of the published values); phase-distance correlation; comparison with
  epoch RVs; an eclipse search in epoch photometry.
- SB1 cuts (Sect. 2.2, p. 3):

```text
significance > 20
rv_n_good_obs_primary > 20
all_source_rvs.grvs_mag < 13.5
M2,min > 5 Msun ; M2,min - 3 sigma > M1 + 3 sigma ; M2,min > 2 M1
```

- Sources are "uncertain" if $M_{2,\mathrm{min}}\le2M_1$, or if no luminous-companion mass is available
  (Sect. 2.1, p. 3). Hot subdwarfs (BH6, BH10) get $M_1=0.45\pm0.1\,M_\odot$.

## Results and validation

- Of the 26 systems, 20 have periods of about 600 to 4400 d (the abstract says about 600–3000 d), 6 are shorter
  than 200 d, including BH4 at 1.88 d. One BH has a white dwarf companion and two have sdB companions. Most BH
  masses are below 20 $M_\odot$; BH3 (about 31) and BH15 (about 37) are the exceptions. Most systems lie
  at 1–2 kpc, five are within 0.6 kpc and BH21 is at about 200 pc (abstract, p. 1; Table 1, p. 7).
- 20 astrometric sources were flagged by `astro_scanangle_ampl35_over_error`, the bootstrap found 56 unreliable
  solutions, and 16 have RVs incompatible with the orbit (Sect. 2.1, p. 3). None of the solid solutions shows
  a suspicious scan-angle dependence in the phase-distance test (p. 3–4).
- Ground-based RVs agree with the Gaia solutions for BH16, BH17 and BH22 (Sect. 2.5, p. 4) and BH18 (Fig. 3,
  p. 7).
- Cygnus X-1 has no DR4 orbit because its period is too short, but folding its epoch astrometry at the known
  period gives $a_0=0.043\pm0.011$ mas (Sect. 4.4, p. 9).
- Population estimate: about $10^{-7}$ long-period dormant BH binaries per star, implying about $10^4$ in the
  Galaxy and "a few times $10^4$ at least" including shorter periods (Sect. 6, p. 11). The abstract quotes
  $10^5$ or more.

## Caveats and usage advice

- "We emphasise that this catalogue is clearly not complete" (Sect. 3, p. 5). Only two-body solutions were
  used. Accelerations, spectroscopic trends, multiple orbits and resolved pairs were not searched.
- The NSS filters removed spurious solutions and some genuine ones (Sect. 3, p. 5).
- GSP-Phot can be badly wrong for these stars. For BH15 it gives 4.1 kpc instead of 2.76 kpc and a primary
  mass of 4.38 instead of $0.8\pm0.1\,M_\odot$ (Sect. 4.2, p. 8).
- BH4's epoch RVs scatter more than their uncertainties imply (Sect. 4.1, p. 7).
- Published astrometric binaries require $\varpi/\sigma_\varpi>7$, so distances are limited by parallax
  precision rather than BH mass (Sect. 6, p. 11).
- Use `confidence_level = 1` for the solid sample.

## Extragalactic relevance

None stated in the paper. All 26 systems are Galactic, at 0.2 to about 2.8 kpc. "Nearby galaxies" appears only
in the comparison sample of 19 black-hole X-ray binaries (Sect. 5, p. 9). Our inference: no Magellanic Cloud or
other-galaxy binaries are reported, so the paper offers no extragalactic contamination information.

## Where to look in the paper

- Table 1 (p. 7): parameters of the 26 solid systems. Figs. 1–2: orbits. Fig. 4: CMD. Fig. 5: Galactic positions.
- Fig. 9 (p. 11): comparison with X-ray binaries. Fig. 10: period versus eccentricity.
- Appendix A (p. 19): bootstrap test. Appendix B: a candidate disfavoured by RVS data. Appendix C (p. 20): data model.

## Errata and open questions

- The abstract's period range (about 600–3000 d for 20 systems) does not cover BH3 at 4399.63 d. The
  introduction quotes preliminary BH3 values (about 4200 d, 33 $M_\odot$), while Table 1 gives 4399.63 d and
  31.11 $M_\odot$ (Sect. 1, p. 2; Table 1, p. 7).
- The Galactic population estimate differs between the abstract ($10^5$ or more) and the body.
- Check the final archive schema for `bh_two_body_orbit`.
