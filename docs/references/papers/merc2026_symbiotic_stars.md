# Merc et al. 2026: symbiotic star candidates

| Item | Value |
| --- | --- |
| Citation | Merc, J., Rimoldini, L., Chornay, N., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4. Processing and validation of symbiotic star candidates |
| DOI | [10.1051/0004-6361/202663133](https://doi.org/10.1051/0004-6361/202663133) |
| Local copy | `aa63133-26.pdf`, 12 pages, manuscript dated 2026-11-17 |
| Bibliography key | `merc2026_symbiotic_stars` |
| Topics | Symbiotic stars, supervised classification, synthetic H-alpha photometry |
| Used on | [Variability](../../core/variability.md) |

## What the paper delivers

Symbiotic stars have no dedicated pipeline; they are the class `SYST` of the supervised variability classification. The paper describes a curated training set of 336 confirmed symbiotic stars, the manual validation of the classifier output, and the resulting 468 sources published with best class `SYST`, 75 of them new candidates (abstract, p. 1; Sect. 3.1, p. 5). Synthetic H-alpha photometry from the XP spectra removes the main DR3 contaminants, pulsating red giants (abstract, p. 1).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `vari_classifier_result` | `classifier_best_class_name`, `classifier_best_class_prob`, `prob_syst` with `classifier_name` `Ovr` or `OvrCv` | Sect. 3.1, p. 5 |

Counts: 400 confirmed systems, 360 with a usable Gaia counterpart, 336 in the training set (Sect. 2, p. 3). The classifier gave 595 sources with $P_{Ovr}\geq0.5$ (including 11 training-set sources); 127 were rejected and 468 kept (Sect. 3.1, p. 4–5). The complete classifier output stays in the archive, so users can use their own thresholds (Sect. 3, p. 3).

```sql
SELECT DISTINCT(source_id)
FROM gaiadr4.vari_classifier_result
WHERE classifier_best_class_name = 'SYST'
```

## Method

- Training uses only confirmed systems from the New Online Database of Symbiotic Variables (NODSV), with every Gaia counterpart checked against infrared properties. About 9 per cent of the DR3 cross-match had wrong identifications (Sect. 2, p. 3).
- New features: synthetic SDSS, Johnson–Kron–Cousins and IPHAS (r, H-alpha, i) colours from XP spectra (Sect. 3, p. 3).
- Rejection rules: no 2MASS counterpart and $P_{Ovr}<0.8$; $J-H<0.60$ mag; $J-H<0.78$ mag and $P_{Ovr}<0.8$; $W1-W4>7$ mag. These removed 76 sources, and 51 more were removed after inspecting light curves and the literature (Sect. 3.1, p. 4–5).

## Results and validation

- Contamination is 127/595 = 21.3 per cent, a lower limit. Recovery of the 340 confirmed symbiotics by the cross-validated classifier is 238/340 = 70.0 per cent, which is not the completeness for the Galactic population (Sect. 5, p. 8).
- 75 sources are new symbiotic candidates; virtually all show strong H-alpha emission (Sect. 4.2, p. 7).
- Remaining contaminants are Be stars, planetary nebulae and post-AGB stars (Sect. 7, p. 10).

## Caveats and usage advice

- The classifier has no extinction input, so reddened hot emission-line stars mimic symbiotics (Sect. 3.1, p. 5).
- The new candidates need spectroscopic confirmation (Sect. 4, p. 6).
- About one third of training objects have a cross-validated probability below 0.5, mostly accretion-only or Mira-dominated D-type systems that resemble long-period variables (Sect. 3.2, p. 5).

## Extragalactic relevance

Minor. Magellanic Cloud symbiotics were in the training set, and classification there is more contaminated, with a larger rejected fraction (Sect. 3.1, p. 5). Symbiotics in M31, M33, NGC 205 and NGC 6822 were excluded as too faint (Sect. 2, p. 3). The candidate `Gaia DR4 4668711162507220352` is SMP LMC 104A in the LMC (Sect. 6, p. 10).

## Where to look in the paper

- Fig. 2 (p. 4): infrared colours. Fig. 3–4 (p. 5–6): colour–magnitude diagrams. Fig. 6 (p. 7): Ovr versus cross-validated probabilities. Fig. 8–9 (p. 9–11): example light curves. Table A.1 (p. 12): the 75 new candidates.

## Errata and open questions

- The footnote on p. 5 states that WRAY 15-1180 (`Gaia DR4 5852529218799852288`) is inadvertently missing from the published sample (Sect. 3.1, p. 5). Check the archive.
