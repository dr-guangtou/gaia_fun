# Gaia Collaboration, Ségransan et al. 2026: brown-dwarf desert and multiple systems

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Ségransan, D., Delisle, J.-B., Sahlmann, J., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Exploring the brown-dwarf desert and the architectures of multiple systems from stellar companions down to giant planets |
| DOI | [10.1051/0004-6361/202663449](https://doi.org/10.1051/0004-6361/202663449) |
| Local copy | `aa63449-26.pdf`, 47 pages, accepted 2026-11-27 |
| Bibliography key | `segransan2026_brown_dwarf_desert` |
| Topics | Non-single stars, brown dwarfs, exoplanet candidates, twin binaries, mutual inclinations |
| Used on | [Non-single stars](../../core/non_single_stars.md) |

## What the paper delivers

The paper builds on the exoplanet-pipeline orbits of Sahlmann et al. 2026. It merges the original and
supplementary runs into one catalogue of 150 059 sources and adds orbit-quality statistics, a strict
selection and a probabilistic classification of dark versus bright companions (Sect. 2, p. 3–4;
Sect. 3, p. 4–10). It defines the candidate lists Gaia-ASOI (1 016 candidates below 30 $M_{\mathrm{Jup}}$)
and Gaia-BDASOI (2 092 between 30 and 100 $M_{\mathrm{Jup}}$), flags 2 625 white-dwarf-companion
candidates and builds a "gold" sample of 1 800 companions (Sect. 3.6, p. 10–11; Sect. 7, p. 27). It
locates the brown-dwarf desert, studies 730 strict two-Keplerian systems and shows four individual
systems (Sects. 4–6). Intrinsic occurrence rates are not derived (Sect. 2.3, p. 4).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `nss_orbital_alternative_validation_criteria_k1_a0` | Extended orbit statistics, `strict_sample`, `p_dark`, `c_bright`, candidate identifiers and flags for single-Keplerian solutions | Sect. 3.6, p. 10; Appendix A, p. 34; Table C.3 |
| `nss_orbital_alternative_validation_criteria_k1_a23` | Extended statistics for solutions with acceleration or jerk | Appendix A.1, p. 34 |
| `nss_orbital_alternative_validation_criteria_k2_a0` | Extended statistics, `hill_ratio`, masses and `mutual_inclination_posterior` for two-Keplerian solutions | Sect. 5.3, p. 17 |
| `nss_masses`, `nss_masses_supp` | Host masses, companion mass intervals, `exoplanet_candidate_hrd_proba`, `lowmass_candidate_hrd_proba` (existing DR4 tables, used here) | Sect. 3, p. 4 |

- Each validation table has one row per source of the merged sample. Key columns are `source_id`,
  `solution_type`, `model_type` and `solution_origin`. "Using `source_id` alone across both runs can
  return two solutions for the same source" (Appendix A.1, p. 34).
- Extended statistics: `dbic_k0`, `dbic_k1`, `dbic_k1_hp`, `dbic_k2_hp`, `dbic_k1_a0_h0`,
  `dbic_k1_a2_h0`, `periodogram_period`, `periodogram_log10fap`, `periodogram2_period`,
  `periodogram2_log10fap`, `dfreq_h3`, `dfreq2_h3`, `scanangle_ampl_h3`, `semi_major_axis_h3`,
  `semi_major_axis2_h3`, `reduced_chi2_without_jitter`, `reduced_chi2_with_jitter` (Table A.1, p. 35).
  $\Delta$BIC is BIC(alternative) minus BIC(adopted), so positive values favour the adopted orbit; FAPs
  are stored as $\log_{10}$ FAP (Appendix A.2, p. 34).
- K1A0-specific columns (Table C.3): `m1_g_rp_eem`, `m1_origin`, `m2_dark`, `spectral_type_eem`,
  `spectral_range`, `tier`, `metallicity_conditionned` (spelling as in the paper), `p_dark`, `c_bright`,
  `p_dark_raw`, `c_bright_raw`, `gaia_candidate_id`, `white_dwarf_candidate`, `gold_sample`. The CMD
  columns are empty for 13 694 sources outside the fitted domain.
- K2A0 additions: `hill_ratio`, `mass_inner`, `mass_outer`, `mass_inner_origin`, `mass_outer_origin`, and
  `mutual_inclination_posterior`, an array of 180 values on 1° bins (Sect. 5.3, p. 17).
- Merged sample (Table 1, p. 3), loose / strict: K1A0 `OrbitalAlternative` 135 489 / 117 583; K1A2
  `OrbitalAlternativeAcceleration` 9 127; K1A3 `OrbitalAlternativeJerk` 4 355; K2A0
  `OrbitalAlternativeMultiple` 1 088 / 730. Total 150 059. These counts differ from the per-table counts
  of Sahlmann et al. because for the 771 sources in both runs only the supplementary solution is kept
  (Sect. 2.1, p. 3).
- Gaia-ASOI and Gaia-BDASOI need $P_{\mathrm{dark}}>0.5$ and $C_{\mathrm{bright}}<0.1$. They come from all
  K1A0 strict solutions and from loose-only solutions with $500\le P<2500$ d (Sect. 3.6, p. 11; Table 3).
  Identifiers are `Gaia-ASOI-NNNNN` and `Gaia-BDASOI-NNNNN`. The mass intervals are "operational ... not
  physical classifications" (Sect. 1, p. 2).
- Gold sample (Sect. 4.1–4.2, p. 11): K1A0 strict, $0.52\le G-G_{RP}<1.02$, good GSP-Spec metallicity,
  $P_{\mathrm{dark}}\ge0.90$ and $C_{\mathrm{bright}}<0.1$, $d<200$ pc, $\varpi/\sigma_\varpi>10$,
  $M_{2,\mathrm{dark}}<120\,M_{\mathrm{Jup}}$, $300\le P<3000$ d. It has 1 800 companions: 646 below
  23.1 and 566 below 13 $M_{\mathrm{Jup}}$ (Sect. 6.1, p. 20).

## Method

- **Photocentre orbit.** $a_{\mathrm{phot}}=a|B-\beta|$ with $B=q/(1+q)$ and $\beta=\ell/(1+\ell)$, where $\ell$
  is the G-band flux ratio. The mass function is $f_m=(M_1+M_2)|B-\beta|^3$. The dark mass
  $M_{2,\mathrm{dark}}$ sets $\beta=0$. A small $M_{2,\mathrm{dark}}$ can mean a faint low-mass companion or
  a bright near-equal-mass one (Sect. 3.1, p. 5).
- **CMD classifier.** A reference single-star "ridge" in $(M_G, G-G_{RP})$ is built from 1 327 399 DR4 stars
  with G < 21, $d\le200$ pc and $\varpi/\sigma_\varpi>10$; the twin sequence lies at $-0.753$ mag. The
  residual is conditioned on the GSP-Spec metallicity `mh_gspspec_calib` where available (Sect. 3.2–3.3,
  p. 6–7; Appendix B, p. 34–35). Two Voigt profiles describe dark and bright populations, giving
  $P_{\mathrm{dark}}(x)=w_dV_d/(w_dV_d+w_bV_b)$ and a contamination estimate $C_{\mathrm{bright}}$ (Eqs. 5–6,
  p. 7). Mass tiers T1 to T4 are below 120, 120–240, 240–516 and above 516 $M_{\mathrm{Jup}}$ (the last
  being the white-dwarf branch near 0.58 $M_\odot$) (Sect. 3.3, p. 7).
- **Mutual inclination.** $\cos J=\cos i_1\cos i_2+\sin i_1\sin i_2\cos(\Omega_2-\Omega_1)$, with $\Omega$
  known only modulo $\pi$. The population distribution uses the hierarchical Bayesian method of Delisle
  (2026) (Sect. 5.2, p. 16).
- **Joint fits.** Epoch astrometry and RVS velocities for 60 triples, with `kepmodel` and MCMC (`samsam`)
  (Sect. 5.4, p. 17–19). The completeness correction is first order and uses the median parallax
  uncertainty (Sect. 4.3.1, p. 13; Appendix E).

## Results and validation

- The strict cut keeps 86.8% of the K1A0 and 67.1% of the K2A0 solutions. These fractions do not measure
  completeness (Sect. 2.3, p. 4).
- At the $P=50\,000$ d search boundary there are 81 K1A0 solutions, 54 of them strict. None belongs to the
  candidate or gold samples (Sect. 2.3, p. 3–4).
- For G9–M1.5 hosts the predicted bright contamination is 1.3% at $P_{\mathrm{dark}}>0.9$ and 2.1% at
  $P_{\mathrm{dark}}>0.5$. For F0–G9 and M-dwarf hosts no clean dark sample can be isolated (Sect. 3.4,
  p. 8–9).
- Desert: the density floor is about 15–35 $M_{\mathrm{Jup}}$ with a minimum at 20.2 [18.9, 22.3]
  $M_{\mathrm{Jup}}$. The host-metallicity transition is at $23.1\pm1.2\,M_{\mathrm{Jup}}$, with median
  [M/H] of +0.21 below and +0.06 above (Sect. 4.3.2, p. 13; Table 5). The mass-ratio minimum over G0–K9
  hosts is $q_{\mathrm{dip}}=0.0242$ (0.0232–0.0252) (Sect. 3.5, p. 9).
- Mutual inclinations: the 730 strict triples favour alignment, with most below 60°. Systems with period
  ratio below 30 peak at 0°, while wider ones show a secondary peak near 45° and a tentative one near 135°,
  possibly from the ZLK effect (Sect. 5.2, p. 16–17).
- For 60 triples with spectroscopic double-SB1 solutions the RVs confirm both periods with
  FAP < $10^{-8}$ (Sect. 5.4, p. 19).
- Showcases (Sect. 6, p. 20–26): 16 known companions and 4 new planets around transiting-planet hosts
  (TOI-1260, K2-284, TOI-1533, TIC 390586021); Kepler-1541, whose companion is a likely white dwarf of about
  0.93 $M_\odot$; PDS 70 e at $P=852\pm24$ d with $M_{2,\mathrm{dark}}=8.6\pm1.3\,M_{\mathrm{Jup}}$; Gaia-14,
  a likely circumbinary planet of about 20 $M_{\mathrm{Jup}}$; and Gaia DR4 5067447679929532032, a triple
  star that mimics a circumbinary brown dwarf.

## Caveats and usage advice

Loose (published) and strict criteria (Table 2, p. 4):

```text
Quantity            LOOSE (K1A{0,2,3}, K2A0)      STRICT K1A0   STRICT K2A0
varpi/sigma_varpi   > 2                           > 5           -
a_s,j/sigma_as,j    > 0.5                         > 2           > 2
dnu_H3,j [d^-1]     < 0.0015                      -             -
f_m,j [Msun]        < 0.5                         < 0.5         -
FAP0                < 0.5                         < 0.01        -
FAP1                - (K1), < 0.01 (K2A0)         -             -
dBIC_K0             > 0 (K1)                      > 5           > 20
dBIC_K1             > 0 (K2A0)                    -             > 20
Visibility periods  N_vis >= N_par + 2            -             >= 28
|1/P0 - 1/P1| [1/d] -                             -             > 0.0015
sigma_varpi [mas]   -                             -             < 0.04
```

- A negative `dbic_k1_hp` means the signal is better described as a scan-angle artefact than as an orbit
  (Sect. 2.2, p. 3).
- The abstract states that "there remain a significant fraction of spurious solutions, precluding reliable
  population studies" (abstract, p. 1). K1A2 and K1A3 solutions seem more affected and are not analysed
  (Sect. 3, p. 4).
- The classifier applies only to main-sequence-like single-Keplerian hosts. It excludes white-dwarf hosts and
  strongly over-luminous systems, and it does not work for pre-main-sequence stars (PDS 70 has
  $P_{\mathrm{dark}}=0.04$ without that implying a bright companion) (Sect. 3, p. 4; Sect. 6.3, p. 22).
- Masses assume a dark companion. The `nss_masses` primary masses are on average 1.09 times the
  colour-based ones for the gold sample (Sect. 3.6, p. 10).
- The host-mass dependence of the desert location is tentative and could be a selection effect
  (Sect. 4.4, p. 15). Eccentricity trends cannot be tested because of large uncertainties
  (Sect. 4.3.4, p. 14).
- GSP-Spec metallicities keep a colour-dependent offset (Sect. 4.3.2, p. 13).

## Extragalactic relevance

None stated in the paper. Our inference: the scan-angle diagnostics (`astro_scanangle_red_chi2` in
`spurious_signal`) used to build the reference sample are more specific than RUWE for partially resolved
companions, since an extra RUWE < 1.4 cut removes only 0.5% of the reference (Appendix B.1, p. 34). Twin
binaries mimicking small photocentre motion are the same physics that makes unresolved doubles perturb
positions of compact sources.

## Where to look in the paper

- Table 1 (p. 3) families; Table 2 (p. 4) cuts; Fig. 1 (p. 5) effect of the strict selection.
- Figs. 3–6 (p. 7–9) CMD classification; Table 3 (p. 11) candidate counts.
- Figs. 9–11 (p. 12–14) desert and metallicity; Table 5 (p. 13).
- Figs. 14–15 (p. 16–17) mutual inclinations; Table 7 (p. 21) known companions.
- Table C.3 and Appendix E: column definitions and completeness.

## Errata and open questions

- Table 3 subtotals (987 and 1 784) only reach 1 016 and 2 092 after adding the G > 14 columns.
- Our reading of the strict-criteria table was checked against the PDF image, not only the text extraction.
- Check the DR4 data model for the final names of the validation tables and the spelling of
  `metallicity_conditionned`.
