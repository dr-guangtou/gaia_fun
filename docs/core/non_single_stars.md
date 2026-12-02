# Non-single stars

This page answers the question: which non-single-star (NSS) products does Gaia DR4 contain, how do they
join to `gaia_source`, how reliable are the orbits, and what are the main science samples (exoplanets,
brown dwarfs, dormant black holes, masses)? It is written for an astronomer who knows astrometry but not
the Gaia NSS pipelines, and who wants to use the orbits or avoid being misled by them. Gaia jargon is
explained where it first appears.

## In short

- DR4 has six NSS-related tables with 3.4 to 22.8 million rows each (`nss_two_body_orbit` 5,901,111;
  `nss_acceleration_astro` 3,365,947; `nss_resolved_pair` 22,829,105; `nss_masses` 4,323,300;
  `nss_multiple_orbits` 16,681; `rvs_two_body_orbit` 638,966)
  ([DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4)).
- Join the tables to `gaia_source` on `source_id`; join the exoplanet-pipeline tables on `source_id` and
  `solution_type`, because one source can have solutions from two processing runs
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 5, p. 8;
  [Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Appendix A.1, p. 34).
- About 3 million sources have no parallax or proper motion in `gaia_source` because their astrometry
  comes from an NSS solution; take it from the NSS tables
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The exoplanet-pipeline orbits are not a clean sample: the authors state that "a significant fraction of
  spurious solutions" remains and that population studies are not yet reliable
  ([Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), abstract, p. 1).
  Contamination is largest for periods below 10 d
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 6.1, p. 11).
- 26 solid dormant black-hole binaries, 23 of them new, are listed among 126 entries of
  `bh_two_body_orbit`
  ([Mazeh et al. 2026](../references/papers/mazeh2026_dormant_black_holes.md), Sect. 3, p. 5).
- Brown-dwarf and planet candidate lists (Gaia-ASOI 1 016, Gaia-BDASOI 2 092) and a 1 800-companion gold
  sample come with a dark-versus-bright companion probability
  ([Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Sect. 3.6, p. 10;
  Sect. 6.1, p. 20).
- Dynamical masses for 637 stars constrain a new mass-luminosity relation
  ([Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), abstract, p. 1), and a
  new product gives RVS-based velocities for 638 966 astrometric binaries
  ([Bashi et al. 2026](../references/papers/bashi2026_line_integral_binaries.md), abstract, p. 1).
- None of the four papers discusses galaxies or quasars; see the note at the end of the evidence sections.

## What is in the release

DR4 is based on 66 months of data, about twice the 34 months of DR3, so more and longer orbits are
possible. Several pipelines write to the NSS tables. Each row carries a `solution_type` that names the model
and the pipeline.

| Table | Rows | Content | Source |
| --- | --- | --- | --- |
| `nss_two_body_orbit` | 5,901,111 | Orbital solutions of the unresolved-binary, spectroscopic, combination and exoplanet pipelines | [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) |
| `nss_acceleration_astro` | 3,365,947 | Acceleration and jerk solutions of the unresolved-binary pipeline | [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) |
| `nss_multiple_orbits` | 16,681 | Exoplanet-pipeline solutions with acceleration, jerk or two Keplerians | [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) |
| `nss_resolved_pair` | 22,829,105 | Resolved pairs with acceleration or jerk solutions | [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) |
| `nss_masses` | 4,323,300 | Component masses and flux ratios for NSS solutions | [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) |
| `rvs_two_body_orbit` | 638,966 | Systemic velocity and RV semi-amplitude from RVS spectra, new in DR4 | [DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) |
| `nss_two_body_orbit_supp`, `nss_multiple_orbits_supp` | 3 243 and 1 153 exoplanet solutions | Supplementary run for very bright stars | [Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Table 2, p. 8 |
| `nss_orbital_alternative_validation_criteria_k1_a0`, `_k1_a23`, `_k2_a0` | one row per merged solution | Extended orbit statistics, strict-sample flag, dark-companion probability | [Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Appendix A, p. 34 |
| `bh_two_body_orbit` | 126 | Dormant black-hole candidates with a confidence level | [Mazeh et al. 2026](../references/papers/mazeh2026_dormant_black_holes.md), Sect. 3, p. 5 |
| `resolved_pair_orbit` | 480 | New orbits of resolved pairs, about 100 with well-constrained masses | [Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 3.4, p. 7 |
| `nss_epoch_flags` | not stated | Per-CCD usage flags (`al_ccd_used`), through DataLink | [Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 2.2.1, p. 3 |

The 1 153 in the `_supp` row is our sum of 732 + 384 + 37 from Table 2 of Sahlmann et al.
The row counts of the first six tables are the official archive counts; the papers' own counts refer to
subsets, for example the exoplanet pipeline's 150 830 solutions
([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 5, p. 8).

### Solution types and pipelines

| Pipeline | `solution_type` values named in the papers | Where described |
| --- | --- | --- |
| Unresolved-binary (astrometric) | `Orbital`, `OrbitalPoorlyConstrained`, acceleration and jerk types such as `JerkColour` | Sahlmann et al. 2026, Sect. 5.1.2, p. 9 |
| Exoplanet | `OrbitalAlternative`, `OrbitalAlternativeAcceleration`, `OrbitalAlternativeJerk`, `OrbitalAlternativeMultiple` | Sahlmann et al. 2026, Table A.1, p. 15 |
| Spectroscopic | `SB1`, `SB2`, `SB1SB1` | Sahlmann et al. 2026, Sect. 5.1.3, p. 9 |
| Combination | `AstroSpectroSB1`, `AstroSpectroSB2`, `EclipsingSpectroSB2` | Babusiaux et al. 2026, Sect. 2, p. 2 |
| Resolved pairs | `ResolvedPairAcceleration`, `ResolvedPairJerk`, `DiverseAcceleration`, `DiverseJerk` | Babusiaux et al. 2026, Sect. 3, p. 5 |

The exoplanet pipeline fits 21 models named `K{0,1,2}A{0,2,3}H{0,3,5}` (number of Keplerians, acceleration or
jerk order, scan-angle harmonics) and exports four of them. It selects with the Bayesian information
criterion (BIC) and requires two Keplerians to beat the best alternative by 20 in BIC
([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Table 1, p. 5; Sect. 4.1,
p. 6-7). It processed 5 798 902 mostly nearby sources (within about 200 pc) and published 150 830 solutions for
150 059 sources (Sect. 2.1, p. 2; Sect. 5, p. 8).

## How to join the tables to `gaia_source`

- `source_id` is the key to `gaia_source` (2,000,033,276 rows) and to all NSS tables.
- A source can have several NSS solutions of different type. For the exoplanet pipeline the original and the
  supplementary run give 771 sources with two solutions of different `solution_type`; a supplementary solution
  is published only if the original table has none of that `solution_type`
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 4.4, p. 7;
  Sect. 5, p. 8). Joining on `source_id` alone across both runs can return two rows
  ([Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Appendix A.1, p. 34).
- 12 405 sources have both an `OrbitalAlternative` and an `SB1` solution, and about 84 000 have an `Orbital` or
  `OrbitalPoorlyConstrained` solution as well as an exoplanet-pipeline one, so the same star can carry
  competing orbits ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md),
  Sect. 5.1.2-5.1.3, p. 9).
- The `bit_index` field says which part of the stored correlation matrix applies to the orbital parameter set in use
  (Sect. 4.4, p. 7).
- `ruwe` is null in `gaia_source` for NSS astrometry origins; the data model recommends `astrometric_gof_al`
  ([DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)). See
  [Astrometry](astrometry.md) for the astrometric columns.
- Sources without parallax and proper motion in `gaia_source`: 2,995,624 `JerkColour`, 539,790
  `OrbitalPoorlyConstrained` and 1,108 `AstroSpectroSB2` solutions, about 3 million in total
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)). Take parallax and proper motion from the
  NSS table of the solution. Other release problems are listed in [Known issues](../release/known_issues.md).

## How reliable are the orbits

### Selection and published filters

The published exoplanet-pipeline solutions passed the following filters for a single Keplerian
([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 4.2, p. 7):

```text
parallax / parallax_error > 2
a0,1 / sigma_a0,1 > 0.5
|1/P1 - 1/P_K1A*H3,best| < 0.0015 day^-1
f_m,1 < 0.5 Msun
BIC(K0A*H*) - BIC1 > 0
```

Two Keplerians need the same significance, frequency and mass-function cuts for the second orbit (Sect. 4.4,
p. 7). Ségransan et al. call these the loose criteria and add a strict set:

| Quantity | Loose (K1A{0,2,3}, K2A0) | Strict K1A0 | Strict K2A0 |
| --- | --- | --- | --- |
| `parallax` over its error | > 2 | > 5 | not applied |
| Semi-major axis over its error | > 0.5 | > 2 | > 2 |
| False-alarm probability of the no-orbit periodogram (FAP0) | < 0.5 | < 0.01 | not applied |
| $\Delta$BIC against no orbit (K0) | > 0 (K1) | > 5 | > 20 |
| $\Delta$BIC against one orbit (K1) | > 0 (K2A0) | not applied | > 20 |
| Visibility periods | at least number of parameters + 2 | not applied | at least 28 |
| Period separation of the two orbits | not applied | not applied | > 0.0015 d$^{-1}$ in frequency |
| Parallax error | not applied | not applied | < 0.04 mas |

Source: [Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Table 2, p. 4
(the two-orbit false-alarm cut FAP1 < 0.01 and the frequency-difference cut of the loose set are omitted here for
space). The strict cut keeps 86.8% of K1A0 and 67.1% of K2A0 solutions, but this is not a completeness
(Sect. 2.3, p. 4). Merged sample: 135 489 K1A0 (117 583 strict), 9 127 K1A2, 4 355 K1A3 and 1 088 K2A0 (730
strict), 150 059 in total (Table 1, p. 3).

### Validation results

- Orbits with P > 10 d follow the expected isotropic inclination distribution modified by Gaia's sensitivity;
  orbits with P < 10 d do not, so contamination is much larger there
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 5.1.1, p. 8-9).
- Of 12 405 sources with both `OrbitalAlternative` and `SB1` solutions, 10 531 have significance above 10 and
  "generally excellent agreement" in period (Sect. 5.1.3, p. 9). Cross-matching the NASA Exoplanet Archive within
  the Gaia period uncertainty gives 36 systems (Sect. 5.1.5, p. 9).
- Scan-angle signals, caused for example by partially resolved companions, typically appear at periods below
  about 100 d (Sect. 4.2, p. 7). A negative `dbic_k1_hp` means that a scan-angle model describes the data better
  than the orbit
  ([Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Sect. 2.2, p. 3), and
  `spurious_signal` has the corresponding diagnostics.
- The four DR3 false positives do not appear in DR4
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 5.4, p. 11).
- The known-issues note in the exoplanet paper: data before 29 November 2014 were dropped by mistake, and the authors
  recommend that users disregard this filter and use the full span (Sect. 2.2.1, p. 3). 300 solutions that passed
  all other filters were lost to the frequency filter (Sect. 4.3, p. 7).

## Science samples

### Exoplanet candidates

With a mass function $f_{m,1}<10^{-6}\,M_\odot$ there are 1293 `OrbitalAlternative` systems with dark
companions of 16.7, 10.5 and 6.7 $M_{\mathrm{Jup}}$ for hosts of 2, 1 and 0.5 $M_\odot$; 74% have
$\Delta\chi^2>100$ and about 17% have $\Delta\mathrm{BIC}<19$
([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 5.2-5.3, p. 9-11).
The authors state that the catalogue is not a clean or complete planet census and that the pipeline's share of the
forecast 7500 ± 2100 giant planets is "much smaller than 7500" (Sect. 6.1, p. 11; Sect. 6.3, p. 12). Well-known
cases are $\beta$ Pic (P = 1313 ± 54 d, consistent with planet c) and PDS 70 e (P = 852 ± 24 d)
(Sect. 6.4, p. 12; [Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Sect. 6,
p. 20-26).

### Brown dwarfs and the desert

Ségransan et al. classify companions with a colour-magnitude "dark versus bright" probability $P_{\mathrm{dark}}$
and a bright-contamination estimate $C_{\mathrm{bright}}$. Gaia-ASOI (1 016, below 30 $M_{\mathrm{Jup}}$) and
Gaia-BDASOI (2 092, 30 to 100 $M_{\mathrm{Jup}}$) need $P_{\mathrm{dark}}>0.5$ and $C_{\mathrm{bright}}<0.1$;
2 625 white-dwarf-companion candidates are flagged. The gold sample has 1 800 companions, 646 below
23.1 and 566 below 13 $M_{\mathrm{Jup}}$ (Sect. 3.6, p. 10-11; Sect. 6.1, p. 20). The density minimum of the
desert lies at 20.2 [18.9, 22.3] $M_{\mathrm{Jup}}$, and the host-metallicity transition at
$23.1\pm1.2\,M_{\mathrm{Jup}}$ (Sect. 4.3.2, p. 13). For G9-M1.5 hosts the predicted bright contamination is
1.3% at $P_{\mathrm{dark}}>0.9$; for F0-G9 and M-dwarf hosts no clean dark sample can be isolated (Sect. 3.4,
p. 8-9). The 730 strict two-Keplerian systems favour mutual inclinations below 60 degrees (Sect. 5.2, p. 16-17).

### Dormant black holes

The search used orbits of types `Orbital`, `SB1` and `AstroSpectroSB1` and required a companion mass above about
5 $M_\odot$ and above twice the mass of the luminous star. The 26 solid systems comprise 21 `Orbital`, 4
`AstroSpectroSB1` and 1 `SB1` (BH4) solution; 20 have periods of about 600 to 4400 d and 6 are shorter than 200 d.
Use `confidence_level = 1` for the solid sample
([Mazeh et al. 2026](../references/papers/mazeh2026_dormant_black_holes.md), Sect. 2-3, p. 3-5; Table 1, p. 7).
The authors say the list is "clearly not complete" because accelerations, multiple orbits and resolved pairs were
not searched (Sect. 3, p. 5). Gaia BH3 has P = 4399.63 d and $M_2=31.11\,M_\odot$ in Table 1, p. 7.

### Dynamical masses and the mass-luminosity relation

224 `AstroSpectroSB2` systems, 93 resolved pairs, 2 triples and GJ 3522 B give 637 stars with masses from about
30 $M_{\mathrm{Jup}}$ to 2 $M_\odot$. The median mass precision is 8% for the `AstroSpectroSB2` systems and 3% for
the resolved pairs; a two-slope fit of the relation breaks at $0.49\pm0.05\,M_\odot$
([Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 4, p. 11-13; Sect. 5,
p. 13). Luhman 16 has $34.7^{+0.9}_{-1.1}$ and $28.9\pm0.8\,M_{\mathrm{Jup}}$ (Sect. 3.4, p. 7).

### Radial velocities of astrometric binaries

`rvs_two_body_orbit` holds 638 966 sources; a conservative clean sample has 527 511 (352 206 `Orbital`, 114 200
`AstroSpectroSB1`, 61 105 `SB1`). Its elements are draws from a preliminary astrometric solution, so match
to the final NSS orbit by `source_id` and require period and eccentricity to agree within 3 sigma. The
validation is supported only to about $G_{RVS}\simeq13$
([Bashi et al. 2026](../references/papers/bashi2026_line_integral_binaries.md), Sect. 5-6, p. 5-7). See
[Spectroscopy](spectroscopy.md) for the RVS products.

### Extragalactic relevance

The four papers state nothing about galaxies or quasars in the NSS tables.

:::{note}
Our inference: the exoplanet pipeline starts from stars within about 200 pc plus known hosts
([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 2.1, p. 2) and all
26 black holes are Galactic, so extragalactic sources are essentially absent from these samples. The scan-angle
diagnostics are the part that transfers: partially resolved companions imprint spurious signals locked to the
scan angle, and marginally resolved compact extragalactic sources may be affected in a similar way. For
the extragalactic pages see [Extragalactic overview](../extragalactic/index.md).
:::

## Caveats

:::{warning}
Do not treat any NSS orbit as a confirmed planet or companion without checking its period, solution type and
diagnostics. Spurious solutions remain, especially below 10 d, and the filters also removed genuine orbits to an
extent that is "not fully characterised"
([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 6.1, p. 11).
:::

- No source beyond about 200 pc, periods below 1 d or above 50 000 d are covered by the exoplanet pipeline
  (Sect. 6.2, p. 11-12). At the 50 000 d boundary there are 81 K1A0 solutions
  ([Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Sect. 2.3, p. 3-4).
- K1A2 and K1A3 solutions seem more affected by spurious signals and are not analysed by Ségransan et al.
  (Sect. 3, p. 4). The dark-companion classifier applies only to main-sequence-like single-Keplerian hosts and
  fails for pre-main-sequence stars (Sect. 3, p. 4; Sect. 6.3, p. 22).
- Masses assume a dark companion: a small $M_{2,\mathrm{dark}}$ can also be a bright near-equal-mass companion
  (Sect. 3.1, p. 5).
- The calibration model is unavailable for G < 3, which lowers the quoted uncertainties
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 5.2, p. 9).
- GSP-Phot can be badly wrong for dormant-black-hole hosts: for BH15 it gives 4.1 kpc instead of 2.76 kpc
  ([Mazeh et al. 2026](../references/papers/mazeh2026_dormant_black_holes.md), Sect. 4.2, p. 8). Apsis
  parameters are also unreliable for SB2 systems and for pairs closer than 2 arcsec
  ([Babusiaux et al. 2026](../references/papers/babusiaux2026_mass_luminosity.md), Sect. 4, p. 12).
- The `all_source_photometry` table does not remove blended transits, so close pairs can share photometry
  (Sect. 3.3, p. 7). Resolved-pair `gof` values are not comparable with those of other solutions (Sect. 3.2, p. 7).
- The `rvs_two_body_orbit` sample is neither complete nor representative, so counts do not give occurrence rates
  ([Bashi et al. 2026](../references/papers/bashi2026_line_integral_binaries.md), Sect. 8, p. 10).

## Recommended practice

Use the published selections where they exist, and read the validation flags rather than only the solution type.

- For a clean single-orbit sample, start from the strict K1A0 flag of the validation table, which implements the strict
  column of the table above
  ([Ségransan et al. 2026](../references/papers/segransan2026_brown_dwarf_desert.md), Sect. 2, p. 3-4).
- For black holes, use `bh_two_body_orbit` with `confidence_level = 1`.
- For orbits from Bashi et al., apply `max_line_integral` > 0.04 together with the orbit-consistency test above.
- Reject P < 10 d solutions unless the scan-angle statistics in `spurious_signal` (for example
  `astro_scanangle_ampl35_over_error`, `astro_scanangle_red_chi2`) support them.
- Use the full time span, not the 29 November 2014 cut, when refitting epoch astrometry
  ([Sahlmann et al. 2026](../references/papers/sahlmann2026_astrometric_exoplanets.md), Sect. 2.2.1, p. 3).

To recover the parallaxes and proper motions that `gaia_source` lacks for the `JerkColour`,
`OrbitalPoorlyConstrained` and `AstroSpectroSB2` solutions, use the official query copied on the
[known issues](../release/known_issues.md) page; it reads them from `nss_acceleration_astro` and
`nss_two_body_orbit`.

The next query is our own construction and is untested; its column names should be checked
against the [DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/).

:::{tip}
Our suggestion: list the solid dormant black holes and their orbits.

```sql
SELECT source_id, period, eccentricity, mass_function_astro, mass_function_spectro
FROM gaiadr4.bh_two_body_orbit
WHERE confidence_level = 1
```

:::

The official known-issue queries name the solution-type column of `nss_two_body_orbit` and
`nss_acceleration_astro` `solution_type`, not the DR3 name `nss_solution_type`.

## Open questions

- Sahlmann et al. state that `nss_multiple_orbits` holds exoplanet-pipeline results only, but they and Ségransan et
  al. mention `SB1SB1` solutions in it (60 systems) and Babusiaux et al. mention 47; the table's exact contents need the
  data model.
- The totals per solution type for `Orbital`, `SB1`, `AstroSpectroSB2` and `EclipsingSpectroSB2` are not given in these
  papers.
- The abstract of Mazeh et al. quotes about 600 to 3000 d for 20 systems, but BH3 has P = 4399.63 d; it also quotes
  $10^5$ Galactic dormant black-hole binaries against about $10^4$ in the text (Sect. 6, p. 11).
- The PDS 70 e mass differs between papers (8.6 and 9.2 $M_{\mathrm{Jup}}$), and the final spelling of the
  validation-table column `metallicity_conditionned` is unchecked.

## Sources

- [Sahlmann et al. 2026, astrometric orbits for exoplanet discovery](../references/papers/sahlmann2026_astrometric_exoplanets.md)
- [Ségransan et al. 2026, brown-dwarf desert and multiple systems](../references/papers/segransan2026_brown_dwarf_desert.md)
- [Mazeh et al. 2026, dormant black holes in binaries](../references/papers/mazeh2026_dormant_black_holes.md)
- [Babusiaux et al. 2026, mass-luminosity relation](../references/papers/babusiaux2026_mass_luminosity.md)
- [Bashi et al. 2026, line integral analysis of astrometric binaries](../references/papers/bashi2026_line_integral_binaries.md)
- [Gaia DR4 release page](https://www.cosmos.esa.int/web/gaia/dr4) (row counts)
- [Gaia DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)
- [Gaia DR4 data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/)
- [DR4 NSS documentation chapter](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/index.html)
