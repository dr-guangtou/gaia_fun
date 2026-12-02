# Binnenfeld et al. 2026: transiting planet candidates

| Item | Value |
| --- | --- |
| Citation | Binnenfeld, A., Zucker, S., Mazeh, T., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. New transiting planet candidates and Gaia's view of known exoplanets |
| DOI | [10.1051/0004-6361/202662746](https://doi.org/10.1051/0004-6361/202662746) |
| Local copy | `aa62746-26.pdf`, 16 pages, accepted 2026-11-29 |
| Bibliography key | `binnenfeld2026_transiting_planets` |
| Topics | Transiting exoplanets, epoch photometry, sparse sampling |
| Used on | [Variability](../../core/variability.md) |

## What the paper delivers

The paper analyses three groups of sources in the DR4 epoch photometry: 436 sources in a known-planet reference group, 355 previously reported transit-like sources, and 448 sources without a published match, of which 362 survive vetting as new transit-like candidates (abstract, p. 1). New candidates are restricted to $G<15$ mag (Sect. 2, p. 3). Repeated transit-like dimming is found in TESS apertures for 155 of the 362; 52 have adopted periods agreeing with Gaia within 0.1 per cent (abstract, p. 1; Sect. 5.2, p. 10–11).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `vari_planetary_transit` | One row per source: source and processing-solution identifiers, epoch (BJD(TCB) $-$ 2455197.5 d), period (d), depth (mmag), duration (d), `num_in_transit` | Sect. 2.4, p. 4 |

The table holds 1007 of the 1239 analysed sources, including all 448 new-candidate-group sources; 232 reference sources are absent (Sect. 2.4, p. 4). `num_in_transit` counts individual measurements over G, $G_{BP}$ and $G_{RP}$, not distinct events. The parameters are preliminary and have no formal uncertainties on period or epoch (Sect. 2.4, p. 4).

## Method

- Known-planet reference: TEPCat (1 April 2025, 3620 entries, 2712 hosts) searched within $\pm3\sigma$ of the published ephemerides with $S/N_T>6$ (Sect. 2.1, p. 3).
- Candidate preselection: 7185 sources chosen by the supervised variability classifier (thresholds 0.8 for the one-versus-rest and 0.9 for the multiclass model), then a blind SparseBLS search over 0.5–100 d on G, $G_{BP}$ and $G_{RP}$ combined (Sect. 2.1–2.2, p. 3).
- New-candidate cut: $S/N_T\geq7$ and at least three sampled transit events, plus one-author visual vetting; the thresholds are operational and not calibrated false-alarm probabilities (Sect. 2.2–2.3, p. 3).
- Gaia radial velocities are used as a diagnostic with generalised Lomb–Scargle periodograms (Sect. 2.5, p. 4–5).

## Results and validation

- Known planets: with the ephemeris supplied, 242 of 427 usable sources reach $S/N_T>6$ (56.7 per cent). Representation is below about 10 per cent for planets smaller than several Earth radii and above 40 per cent for the largest radii (Sect. 3.2–3.3, p. 5).
- Against TESS for 344 previously reported sources: 119 (34.6 per cent) agree in period within 0.1 per cent; the median depth ratio Gaia over TESS is 0.97 (Sect. 4.1, p. 7).
- New candidates: of 448, 86 were excluded using radial velocities, literature and photometry; 91 of 292 with enough radial velocities reach 90 per cent detection probability for $K=5$ km s$^{-1}$ (Sect. 5.1, p. 9).

## Caveats and usage advice

```text
The retained sources remain transit-like candidates: EBs, stellar variability, and chance alignments of sparse measurements can produce false positives.
```

- Gaia periods, epochs, depths and durations are "preliminary estimates for catalog characterization and follow-up selection" (Sect. 2.3, p. 3). Period recovery depends on how many distinct transits are sampled (Sect. 6.1, p. 11).
- The recovery fractions are not completeness estimates, because known planets were in the classifier training (Sect. 2.1, p. 4).
- Source identifiers can change between releases; check positions as well (Sect. 2.4, p. 4).

## Extragalactic relevance

None stated in the paper. The targets are bright Galactic stars.

## Where to look in the paper

- Fig. 1 (p. 3): construction of the analysis sample. Fig. 12 (p. 7): Gaia versus TESS parameters. Fig. 14 (p. 9): candidate properties. Appendices A and B: host lists and the 86 exclusions.

## Errata and open questions

- Official DR4 table row counts for `vari_planetary_transit` are not given in the paper; check the Gaia archive.
