# Gaia Collaboration, Babusiaux et al. 2026: mass-luminosity relation

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Babusiaux, C., Jorissen, A., Dsilva, K., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Mass-luminosity relation |
| DOI | [10.1051/0004-6361/202663542](https://doi.org/10.1051/0004-6361/202663542) |
| Local copy | `aa63542-26.pdf`, 24 pages |
| Bibliography key | `babusiaux2026_mass_luminosity` |
| Topics | Non-single stars, dynamical masses, resolved pairs, mass-luminosity relation |
| Used on | [Non-single stars](../../core/non_single_stars.md) |

## What the paper delivers

The paper derives dynamical masses and G-band absolute magnitudes from three kinds of DR4 products: the
`AstroSpectroSB2` and `EclipsingSpectroSB2` solutions with masses in `nss_masses`, and resolved pairs flagged
with acceleration or jerk solutions, for which the authors compute new orbits from the epoch astrometry
(abstract, p. 1; Sects. 2–3). A total of 637 stars, with masses from about 30 $M_{\mathrm{Jup}}$ to 2
$M_\odot$, constrain a mean solar-neighbourhood mass–$M_G$ relation, converted to a mass–luminosity relation
with bolometric corrections (abstract, p. 1; Sect. 4, p. 11). The paper is also a useful description of how DR4
handles close pairs of sources (Sect. 3.1, p. 5).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `nss_two_body_orbit` (`AstroSpectroSB2`, `EclipsingSpectroSB2`) | Combined spectroscopic and astrometric or eclipsing orbits | Sect. 2, p. 2 |
| `nss_masses` | Masses and flux ratios, `combination_method` `ASTROSPECTROSB2`, `ECLIPSINGSPECTROSB2` (also `ORBITAL_SB2`, `ECLIPSING_SB2`, not used) | Sect. 2, p. 2–3 |
| `nss_resolved_pair`, `nss_resolved_pair_supp` | Resolved pairs with solution types `ResolvedPairAcceleration`, `ResolvedPairJerk`, `DiverseAcceleration`, `DiverseJerk` | Sect. 3, p. 5 |
| `resolved_pair_orbit` | New orbits from this paper, in the "Performance verification" section of the archive | Sect. 3.4, p. 7; Sect. 5, p. 13 |
| Table 2 of the paper (CDS) | Mean mass–$M_G$–luminosity relation with colours, $T_{\mathrm{eff}}$, $BC_G$, radius and a 1-sigma envelope | Sect. 4, p. 12–14 |

- `resolved_pair_orbit` holds 480 well-converged solutions with $\mathrm{gof}<100$ and S/N on the mass ratio
  above 10. Of these, about 100 pairs have well-constrained masses, and 381 are rough solutions with a mass
  ratio better than 10% (Sect. 3.4, p. 7; Sect. 5, p. 13). Flags include `WD`, `MROnly` (only the mass
  ratio is safe to use) and `TripleMAO`; `phot_g_mag_origin` records how the magnitudes were derived
  (Sect. 3.3–3.4, p. 7–10).
- Counts: 224 `AstroSpectroSB2` systems, 350 `EclipsingSpectroSB2` components, 27 contact binaries, and a
  final sample of 224 AstroSpectroSB2 systems, 93 resolved pairs, 2 triples and GJ 3522 B (Fig. 14, p. 11).
- Of the 103 resolved-pair masses derived, 11% were rejected by the final processing filters and are not in
  the `nss_resolved_pair` tables (Sect. 3, p. 5).
- Official archive row counts (from the Gaia DR4 website, not this paper): `nss_two_body_orbit` 5,901,111;
  `nss_masses` 4,323,300; `nss_resolved_pair` 22,829,105. Known issue on the website: about 3 million sources
  (2,995,624 `JerkColour`, 539,790 `OrbitalPoorlyConstrained`, 1,108 `AstroSpectroSB2`) have no parallax or
  proper motion in `gaia_source`; take them from the NSS tables.
- Close-pair handling is new in DR4 (Sect. 3.1, p. 5): a detection step in the intermediate data updating
  (DIPD) and a cross-match using DIPD coordinates. About 12 million sources exist only through secondary DIPD
  detections.

## Method

- **AstroSpectroSB2.** The mass function is
  $M_2^3\sin^3 i/(M_1+M_2)^2=1.0385\times10^{-7}K_1^3(1-e^2)^{3/2}P$ with $P$ in days and $K_1$ in km/s. It is
  combined with $M_2/M_1=K_1/K_2$ and the astrometric inclination; the flux ratio follows from the astrometric
  mass function (Eqs. 1–2, Sect. 2.1, p. 3).
- **Cuts for the relation** (Sect. 2.1, p. 3): gof below 20, S/N above 10 on the RV semi-amplitude and on both
  mass functions, S/N above 2 on the flux ratio, S/N above 5 on both masses, giants removed. The S/N of the
  semi-amplitudes is recomputed from the MAD of the residuals because the SB2 uncertainties are too small
  (Sect. 2, p. 2).
- **Contact binaries.** With equal temperatures and Roche-lobe-filling components, $L_2/L_1\simeq q^{0.92}$
  (Eq. 5, Sect. 2.2.2, p. 4).
- **Resolved-pair orbits.** The code `BINARYS` (TMB maximum likelihood, then MCMC) fits seven orbital elements,
  the mass ratio, the five barycentre parameters, two pseudocolours and two jitters. Blended transits are always
  dropped, per-transit uncertainties are inflated by a TUWE-like factor, and outliers are rejected; the parallax
  bias correction of Lindegren et al. (2026) is applied (Sect. 3.2, p. 5–7).
- **Relation.** A median spline of $\log M$ against $M_G$ (COBS, 10 knots), using the AstroSpectroSB2 systems
  within 70 pc as the fiducial sample (Sect. 4, p. 11). Bolometric corrections come from the PARSEC
  $G-K_s$–$T_{\mathrm{eff}}$ relation and the `gdr4bcg` tool (Appendix A).

## Results and validation

- The mass–$M_G$ relation is fully consistent with Chevalier et al. (2023). The mass–luminosity relation agrees
  with Eker et al. (2018) down to 0.5 $M_\odot$ and gives higher luminosities below. A two-slope fit breaks at
  $0.49\pm0.05\,M_\odot$ (Sect. 4, p. 12–13).
- The AstroSpectroSB2 systems have median precision 8%, the resolved pairs 3% (Sect. 5, p. 13).
- Luhman 16 has $M_1=34.7^{+0.9}_{-1.1}$ and $M_2=28.9\pm0.8\,M_{\mathrm{Jup}}$, the least massive pair
  (Sect. 3.4, p. 7). Three resolved white-dwarf pairs lie about 5 mag below the main sequence (Sect. 3.4.1, p. 8–9).
- Detached `EclipsingSpectroSB2` systems cannot constrain the classical relation because radii and luminosity
  ratios are degenerate; the contact binaries trace an alternative relation (Sect. 2.2, p. 3–4).
- Example of a cross-match problem: GJ 3522 has a period of 5.5 yr, shorter than the data span. Swapping transit
  assignments recovers $M_1=0.412\pm0.001$ and $M_2=0.234\pm0.001\,M_\odot$ and a parallax of
  $144.34$ mas, instead of 131 ± 2 and 161 ± 2 mas in `all_source_astrometry` (Sect. 3.4.4, p. 11).

## Caveats and usage advice

- Resolved-pair solutions have large gof even after the per-transit inflation, so gof values are not comparable
  with those of well-behaved solutions (Sect. 3.2, p. 7). Use solutions flagged `MROnly` only for mass ratios
  (Sect. 3.4, p. 7).
- Criteria for the pairs used in the relation: S/N above 10 on both masses, MCMC R-hat below 1.12, and period
  below 60 yr (1 sigma) and 100 yr (2 sigma) (Sect. 3.4, p. 7).
- `all_source_photometry` does not remove blended transits, so close pairs can share the same photometry. The
  authors use epoch CCD photometry or SEAPipe photometry instead (Sect. 3.3, p. 7).
- Apsis parameters are unreliable for SB2 systems and for pairs closer than 2 arcsec, because the XP window
  (3.5 × 2.1 arcsec) and RVS window (7.6 × 1.8 arcsec) are blended (Sect. 4, p. 12).
- Many sources with transit cross-match problems may remain to be found for pairs with periods shorter than the
  data span (Sect. 3.4.4, p. 11).
- The AstroSpectroSB2 sample lacks massive stars and the lowest-mass stars; the relation ignores metallicity and
  age (Sect. 4, p. 11–12).
- Known issue cited in the paper: component swaps in `EclipsingSpectroSB` solutions (footnote 3, p. 3).

## Extragalactic relevance

None stated in the paper. Our inference: the close-pair handling matters for crowded fields and compact-source
searches. DR4 flags transits as multi-peak even for magnitude differences up to 5 mag and as blended below
120 mas separation, and the new cross-match improves solutions even at separations such as 0.2 arcsec, with significant
improvements for "high-density regions such as globular clusters" (Sect. 3.1, p. 5). Galaxies and quasars are not discussed.

## Where to look in the paper

- Figs. 1–4 (p. 3–5): mass–$M_G$ diagrams, contact-binary sequence. Fig. 5 (p. 6): multi-peak transits versus
  separation. Fig. 10 (p. 8): resolved-pair masses.
- Table 1 (p. 10): white-dwarf pairs. Fig. 13 (p. 11): transit-swap example. Fig. 14 (p. 11): the 637-star relation.
- Table 2 (p. 14): the mean relation. Appendix A: ADQL for the 50 pc sample.

## Errata and open questions

- Eq. 2 is garbled in our text extraction; check the PDF before quoting it.
- Page numbers of appendix material may be off because the author list is interleaved in the text file.
- The total number of `AstroSpectroSB2` and `EclipsingSpectroSB2` rows in the archive is not given in the paper.
