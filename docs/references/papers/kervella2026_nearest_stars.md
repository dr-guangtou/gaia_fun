# Gaia Collaboration, Kervella et al. 2026: dynamics of the nearest stars

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Kervella, P., Panuzzo, P., Arenou, F., et al. 2026, A&A, accepted 25 November 2026 |
| Title | Gaia Data Release 4. High-accuracy dynamics of the nearest stars |
| DOI | [10.1051/0004-6361/202662807](https://doi.org/10.1051/0004-6361/202662807) |
| Local copy | `aa62807-26.pdf`, 37 pages |
| Bibliography key | `kervella2026_nearest_stars` |
| Topics | Epoch astrometry, nearby stars, binaries, exoplanet candidates |
| Used on | [Astrometry](../../core/astrometry.md), [Stellar samples](../../core/stellar_samples.md) |

## What the paper delivers

The paper fits displacement models to the DR4 epoch astrometry of 359 sources in the 10 pc sample:
linear motion, constant acceleration and jerk, with Keplerian orbits for resolved binaries and
triples (abstract, p. 1; Sect. 1, p. 1). It reports Proxima's tangential velocity to within
$\pm33$ cm s⁻¹ and model-independent binary mass ratios to sub-percent accuracy (abstract, p. 1).
It finds photocentric orbital motion compatible with an exoplanet in 19 single stars, with
masses from 5.2 $M_\oplus$ to 2.3 $M_{\rm Jup}$ and periods of 60 to 5200 days, and long-period
hints in five more (Sect. 5.5, p. 19). It releases the Nearest Stars Dynamics (NSD) catalogue.

## Data products

| Table | Content | Source |
| --- | --- | --- |
| NSD catalogue ("GNSD") in the Gaia archive | 1074 rows: three models (`model_type` = `lin`, `acc`, `jrk`) for each of 358 sources (351 closer than 10 pc); 139 fields | Sect. 3.6, p. 8; Table A.5, p. 36–37 |
| `all_source_astrometry` (ASA) | Source of `tentative_parallax_bias` and of the reference positions | Sect. 2.1, p. 2 |
| DR4 epoch astrometry | Per CCD transit: time, along-scan offset $w(t_i)$ and error, colour factor $C_w$, $\nu_{\rm eff}$ used, scan angle, parallax factor $f_w$ | Sect. 2.1, p. 2; Sect. 3.1, p. 5 |
| NSS `acceleration_astro` | Acceleration and jerk solutions used for comparison | Sect. 3.7, p. 8 |
| Zenodo 10.5281/zenodo.23489011 | Per-star figures, machine-readable binary tables and an extended Table A.8 for 201 single stars | Data availability, p. 21 |

The archive table name of the NSD is not given. Selected NSD columns: `parallax` ("including the
bias correction"), `tentative_parallax_bias`, `tentative_parallax_bias_error`, `pseudocolor`,
`rv_spect`, `rv_astrom`, `accel_ra`, `accel_dec`, `accel_tan`, `jerk_ra`, `jerk_dec`, `jerk_tan`
(with `_error`, `_snr` variants), `chi2_dr4`, `chi2_hip`, `gof`, `hg_pma_norm`, `hg_pma_snr`,
`mass`, `teff`, `correlations` (Table A.5, p. 36–37). Accelerations are in mas a⁻² and jerks in mas a⁻³.
Five very bright stars (Sirius A, Procyon A, Altair, Fomalhaut A, Vega) are in the bright-source
epoch astrometry table and were not analysed; $\alpha$ Cen A and B are absent from the DR4 global solution
(Sect. 2, p. 1–2).

## Method

- **Epoch-level parallax correction.** The parallax bias $\Delta\varpi$ (`tentative_parallax_bias`)
  is removed from each along-scan offset (Eq. 1, p. 2):

```{math}
w_{\rm corr}(t_i)=w(t_i)-f_w(t_i)\,\Delta\varpi
```

  The bias is negative for all stars here, typically $-60$ µas (range $-75$ to $-18$ µas), so the
  correction always increases the parallax. Its uncertainty is taken from Sect. 6.3 of
  Lindegren et al. (2026): 2 to 4.8 µas depending on ecliptic latitude (Sect. 2.1, p. 2).
- **Data selection.** Transits before 11 October 2014 02:54 UTC (JD 2456941.621855), the end of the
  fourth decontamination, are removed, as are blended transits and those with errors more than five
  times the field-of-view scatter (Sect. 2.1, p. 2).
- **Hipparcos.** Positions at J1991.25 are used for 131 sources (37%), only for 5-parameter Hipparcos
  solutions; Hipparcos proper motions, parallaxes and intermediate data are not used (Sect. 2.1, p. 2–3).
- **Models.** Three-dimensional Cartesian propagation with perspective acceleration and light-travel-time
  delay. Parameters: six for linear motion (position, proper motion, parallax, pseudocolour), two more for
  acceleration and four more for jerk. Levenberg–Marquardt fit with errors inflated to unit reduced
  $\chi^2$, a jitter term up to 1.5 mas and 3σ epoch clipping (Sect. 3.1, p. 4–6).
- **Radial velocities.** Spectroscopic values (Gaia RVS and DACE, referenced to HARPS 2003), corrected
  for gravitational and convective shifts. Astrometric radial velocities are a cross-check (Sect. 2.3, p. 3–4; Sect. 3.3, p. 7).
- **Binaries.** Seven orbital elements, five barycentre parameters, two pseudocolours and a mass ratio:
  15 parameters; 24 for hierarchical triples (Sect. 4.1, p. 9–10).
- **Photocentric search.** Periodogram of circular orbits over 10 to 10 000 days. A peak counts when
  the $\chi^2$ contrast exceeds 2% (5σ over a background of 0.38%) and its S/N is at least 3
  (Sect. 5.1, p. 13–15).

## Results and validation

- Astrometric against spectroscopic radial velocity for 34 stars without significant acceleration:
  $\Delta v=-0.11\pm0.24$ km s⁻¹, $\chi^2_{\rm red}=1.85$ (Sect. 3.3, p. 7).
- ASA against NSD for 333 common stars: median differences of 0.4σ in parallax, 1.2σ in position and
  2.2σ in proper motion; 57% of the stars have an acceleration with S/N above 3 (Sect. 3.7, p. 8).
- Proxima, Gaia DR4 only: parallax $768.063\pm0.012$ mas; the HST value of Libralato et al. is
  $768.37^{+0.19}_{-0.16}$ mas, +1.90σ away (Table 1, p. 9).
- Hipparcos–Gaia proper motion anomaly was computed for 125 stars; 36 (29%) have S/N above 3
  (Sect. 3.4, p. 7).
- 28 binaries and 2 triples have orbital solutions; 32 of 60 binaries and 3 of 5 triples did not give
  satisfactory ones (Sect. 4.1, p. 10–11).
- Candidates: $\epsilon$ Eri b ($P=2820\pm380$ d, $M_2=1.20\pm0.27\,M_{\rm Jup}$), GJ 832 b
  ($M_2=0.882\pm0.057\,M_{\rm Jup}$, $P=3600\pm170$ d) and a tentative Proxima signal
  ($P=2106\pm730$ d, $M_2=5.2\pm3.9\,M_\oplus$) (Sect. 5.2–5.4, p. 16–19).

## Caveats and usage advice

- **Archive parallaxes are uncorrected.** The ASA and NSS parallaxes do not include the bias, whereas the
  NSD `parallax` does; Fig. 4 corrected the first two for comparison (Sect. 3.7, p. 8).
- **Parametrisation differs from NSS.** NSD defines position and proper motion exactly at J2017.5 and
  models light-travel time, while NSS uses mean values over the DR4 interval. The NSD jerk solutions
  therefore have lower formal precision (12 µas and 13 µas a⁻¹ against 7.6 and 5.1) but are more
  strongly correlated, and the correlation matrix is provided (Sect. 3.6–3.7, p. 8).
- **Core saturation.** For very bright stars (G < 6) imperfect calibration creates crosstalk between a
  photocentric orbit and the parallactic wobble. Five stars show spurious one-year periods ($\tau$ Ceti,
  $\delta$ Pav, $\beta$ Hyi, Tabit, Rana) and periods of 310 to 410 days are flagged as dubious
  (Sect. 5.1, p. 15). For $\epsilon$ Eri the parallax had to be fixed (Sect. 5.3, p. 18–19).
- **Exoplanet claims are preliminary.** Only circular orbits, no radial-velocity time series, a single
  companion; Lammers and Winn predict a false-positive rate of about 50% for M-dwarf planets
  (Sect. 5.1, p. 16; Sect. 5.5, p. 19).
- **Light-travel time.** Omitting it changes the orbital parameters from negligibly ($\epsilon$ Eri) to
  strongly (Proxima) (Sect. 5.6, p. 20).
- **Duplicate sources.** GJ 338 B has two `source_id` values (1022456104850892928 and
  1022456173572112512) and their epoch data were merged (Sect. 3.2, p. 6).
- **Radial-velocity zero points.** Gravitational and convective shifts are not uniformly documented
  in the literature; the RVS zero point inherits the standard-star system (Sect. 2.3.2, p. 3).

## Extragalactic relevance

None stated in the paper. Our inference: it is a worked example of applying `tentative_parallax_bias` to
epoch data, and of the DR4 epoch-astrometry data model, which any source with epoch astrometry shares.

## Where to look in the paper

- Eq. 1 (p. 2): epoch-level bias correction.
- Fig. 2–4 (p. 7–9): radial velocities, proper motion anomaly, ASA/NSS/NSD comparison.
- Table 1 and Fig. 5 (p. 9–10): Proxima.
- Fig. 7–11 (p. 11–16): binary and triple orbits.
- Fig. 16 (p. 20): masses and periods of the 19 candidates.
- Table A.5 (p. 36–37): NSD column list; Table A.8: the candidate parameters.

## Errata and open questions

- The archive table name of the NSD is not stated.
- The text-extracted formula for the acceleration and jerk terms was garbled; check Eqs. 8 to 11 in the PDF.
- Figure page numbers above are approximate.
