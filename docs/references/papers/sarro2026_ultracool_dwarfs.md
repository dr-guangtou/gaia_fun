# Gaia Collaboration, Sarro et al. 2026: the bottom of the main sequence

| Item | Value |
| --- | --- |
| Citation | Gaia Collaboration, Sarro, L. M., Smart, R. L., Mohandasan, A., et al. 2026, A&A, in press |
| Title | Gaia Data Release 4: The bottom of the main sequence |
| DOI | [10.1051/0004-6361/202663115](https://doi.org/10.1051/0004-6361/202663115) |
| Local copy | `aa63115-26.pdf`, 34 pages, accepted 2026-11-13 |
| Bibliography key | `sarro2026_ultracool_dwarfs` |
| Topics | Low-mass stars, ultracool dwarfs, brown dwarfs, luminosity function, multiplicity |
| Used on | [Stellar samples](../../core/stellar_samples.md), [Extended and compact sources](../../extragalactic/extended_sources.md) |

## What the paper delivers

**Naming clash.** In this paper "UCD" means ultracool dwarfs (late-M, L and T dwarfs; "more than 4000 confirmed ultra-cool dwarfs (UCDs) and imaged exoplanets", Sect. 1, p. 2). It does not mean ultra-compact dwarf galaxies, which the paper never mentions. "ESP-UCD" is the Apsis module for ultracool dwarfs and "GUCDS" the Gaia UCD sample of Smart et al. 2019 (Sect. 4.1, p. 10; Sect. 8.1, p. 19).

The paper builds the Gaia Bottom of the Main Sequence (GBMS) catalogue of non-white-dwarf sources with $M_G>9.5$ mag, which extends below the Jao gap at $M_G\approx 10.2$ into the brown-dwarf regime, using distance posteriors (Sect. 2.1, p. 2). The full catalogue has 89,284,316 sources and the abridged, higher-quality version 37,866,930 (Sect. 2.1, p. 3; Sect. 2.2, p. 4). The paper also gives a selection function, luminosity functions, activity trends across the Jao gap, wide binaries, kinematic ages, chemodynamics and new astrometric solutions for 61 ultracool dwarfs (abstract, p. 1).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `gbms` | Full catalogue of about 89 million sources, plus 89,872 NSS sources flagged in `from_nss` | Sect. 2.1, p. 2; Data availability, p. 24 |
| `gbms_multiples` | Binary and higher-order multiple candidates within 500 pc | Sect. 6, p. 14 |
| `gbms_selection_function` | Selection probabilities by sky position and magnitude | Sect. 3, p. 9 |
| `extra_recovered`, `extra_recalculated` (CDS) | Faint recovered targets; 16-column recomputed astrometry | App. D, p. 34 |

Columns named in the paper: `mg_r_med_geo`, `corrected_excess_flux`, `corrected_excess_flux_sigma`, `dens_wd`, `abridged`, `clean`, `inconsistent_ap`, `scan_angle_spurious`, `from_nss`, `banyan_best_hyp`, `banyan_best_group_prob` (Sect. 2, p. 2–7; App. A and C, p. 31, 34). The paper also uses distance-posterior percentiles, radial velocities with origin, Galactocentric velocities and orbit parameters (App. A, p. 31).

Selection (Sect. 2.1–2.2, p. 2–4):

- About 530 million sources of `gaia_source` with $G+5\log(\varpi/1000)+5>8$ mag; $M_G$ from the median of the Bailer-Jones et al. 2021 posterior with the `tentative_parallax_bias` correction.
- White dwarfs removed with a 21-component Gaussian mixture; sources bluer than the white-dwarf sequence removed, with the fit truncated at $G_\mathrm{BP}-G_\mathrm{RP}=2$ mag so as not to remove ultracool dwarfs, whose low-S/N BP fluxes scatter the colour.
- Abridged catalogue: at least ten valid BP or RP observations, random-forest astrometric quality $p>0.05$, `unreliable_astrometry` false or null, and `astrometry_origin` different from `gaia_source_environment`.

## Method

- The random forest uses 14 astrometric diagnostics, 1,271,391 positive and mirrored negative-parallax training examples, 1000 trees; AUC 0.995, F1 0.94 (Sect. 2.2, p. 3).
- Excess flux $C^*=C-f(G_\mathrm{BP}-G_\mathrm{RP})$ with $C=(I_\mathrm{BP}+I_\mathrm{RP})/I_G$ (Eq. 2, Sect. 2.3.3, p. 6).
- Selection function $S_\mathrm{tot}=S_\mathrm{Gaia}\times S_\mathrm{sample}$, using HEALPix level 5 and the GaiaUnlimited package (Eq. 4, Sect. 3, p. 8).
- Luminosity function by the generalised $V_\mathrm{max}$ method with a 95%-completeness limit per pixel, median 20.47 mag (Sect. 4, p. 9).
- Wide pairs: separation $\theta\le 100\times\varpi$ (arcsec, mas), parallax difference below $\max(1\,\mathrm{mas},3\sigma)$, proper-motion difference below 20% and direction within 18°; chance-alignment probability $R(x)=N_\mathrm{chance}/N_\mathrm{candidates}$ in a 7D kernel density (Sect. 6.1–6.2, p. 14–15).
- For ultracool dwarfs with only two-parameter DR4 solutions, a five-parameter fit combines Gaia epoch astrometry with unWISE W2 positions by weighted least squares (Eq. 9, Sect. 8.2, p. 20–21).

## Results and validation

- Simulation check: of 205 million simulated sources with $M_G>9.5$ from $1/\varpi$, 23.7% truly are, about 74% are Milky Way contaminants with true $M_G<9.5$, and 2.5% are extragalactic sources, asteroids and others (Sect. 2.4.1, p. 7).
- Completeness: 70% of LAMOST M3 V or later dwarfs, 85.4% of the APOGEE sample (81.5% abridged) and 99% of GCNS sources (95% abridged) are in the full catalogue (Sect. 2.4.2, p. 7–8).
- The luminosity function agrees with GCNS within 100 pc; a dip at $M_G\approx 16.5$–18.5 persists with `ipd_frac_multi_peak` = 0 and RUWE < 1.4 (Sect. 4, p. 9–10) and after adding recovered ultracool dwarfs (Sect. 8.4, p. 22).
- Chromospheric activity $R'_\mathrm{IRT}$ (150,208 stars), rotation periods (106,271) and flares (4432) vary smoothly across the Jao gap, with no sharp transition (Sect. 5.2–5.4, p. 11–14).
- Multiplicity: 2,115,396 binary and 2,887,258 higher-order candidates within 500 pc; 426,179 and 240,818 with chance-alignment probability below 0.1 (Sect. 6.3, p. 15).
- A subsample of 6,892 stars with GSP-Spec parameters (`rvs_spec_sig_to_noise` > 10, `logchisq_gspspec` < −3) shows two chemical sequences separated by 0.2 ± 0.078 dex (Sect. 7.2, p. 18).
- The final ultracool sample has 4215 objects with $M_G>16$ including 326 additions; for the L6 dwarf 2MASS J14460061+0024519 the combined parallax is 42.8 ± 1.7 mas against 40.3 ± 1.2 mas in the literature (Sect. 8.1–8.2, p. 19–21).

## Caveats and usage advice

The `clean` flag (Sect. 2.3.5, p. 7), in the paper's notation, not ADQL: `abridged` true and

```text
p > 0.3
inconsistentAP = false
mg_r_med_geo > 17.5 mag or |C*| < 3 * sigma_C*
mg_r_med_geo > 17.5 mag or dens_wd < 1e-5 mag^-3
```

which selects 21,328,437 sources, 56% of the abridged catalogue. The paper also suggests removing `phot_proc_flag`=000100 with $p>0.2$ to reduce overdensities towards the Galactic centre (Sect. 2.3.5, p. 7).

- The excess-flux filter is "not of general applicability": a $3\sigma$ cut would remove 22% of GCNS sources (Sect. 2.3.3, p. 6).
- Scan-angle spurious signals: `phot_g_corr_exf` ≤ 0.8, |`phot_g_corr_ipd`| ≤ 0.8, `phot_g_scanangle_sig24` ≤ 8, `astro_scanangle_sig35` ≤ 3.7; the thresholds are approximate (Sect. 2.3.5, p. 7).
- Sources with `gaia_source_environment` astrometry were dropped because of a contaminating vertical strip at $G_\mathrm{BP}-G_\mathrm{RP}\approx 1.5$–2 mag (Sect. 2.2, p. 4; App. B, p. 31).
- Some NSS sources lack parallaxes in `gaia_source`; add `nss_two_body_orbit` and `nss_acceleration_astro` (Sect. 2.1, p. 2).
- Wide-binary fractions exceed literature values, probably because of unbound pairs and contamination (Sect. 9, p. 24).
- Gaia rotation periods are dominated by periods under about 10 d (Sect. 5.3, p. 13).

## Extragalactic relevance

None stated in the paper, which never discusses ultra-compact dwarf galaxies or compact extragalactic searches. It does contain statements about faint red point sources that matter for such searches:

- Ultracool dwarfs "emit most of their radiation at near-infrared wavelengths, and lie close to or below the optical detection limit of Gaia" (Sect. 8, p. 19). Of the known L0 and later dwarfs, 61 have only two-parameter DR4 solutions, so they have no parallax or proper motion in `gaia_source` (Sect. 8.1, p. 19–20). Our inference: such objects can look like faint red compact sources lacking astrometric motion.
- BP fluxes of ultracool dwarfs are low S/N and the colour index scatters widely (Sect. 2.1, p. 3). Even the abridged catalogue has extreme colours up to $G_\mathrm{BP}-G_\mathrm{RP}\approx 15$ mag, mostly for `phot_proc_flag`=000100 sources with `ipd_frac_multi_peak` > 20 (Sect. 2.2, p. 4; App. B, p. 31).
- In the simulated $M_G>9.5$ selection, 2.5% of contaminants are extragalactic sources, which have large parallax errors (Sect. 2.4.1, p. 7).
- The full catalogue shows spurious Magellanic Cloud and Galactic-centre overdensities from poor-quality astrometry (Sect. 2.2, p. 4).
- One L7pec dwarf is split over four `source_id` entries because of fast motion (Sect. 8.3, p. 21–22). Objects blended with background stars or galaxies were removed by hand from the ultracool sample (Sect. 8.4, p. 22).
- Our inference: a high-confidence `clean` GBMS member with a reliable parallax is very probably a Galactic star, but completeness is only 70–99%, so absence from `gbms` proves nothing.

## Where to look in the paper

- Fig. 1–5 (p. 4–6): quality index, colour–magnitude diagrams, sky maps, Kiel diagram.
- Table 1 (p. 7): `phot_proc_flag` frequencies. Fig. 6 (p. 8): selection function. Fig. 7–9 (p. 9–11): luminosity functions.
- Fig. 10–12 (p. 12–14): Jao gap, activity, rotation. Fig. 13–15 (p. 16–17): binaries.
- Fig. 22–24 and Tables 4–5 (p. 21–23): ultracool-dwarf astrometry and luminosity function.
- Appendix A–D (p. 31–34): column list and diagnostics of contaminants (Fig. B.1–B.5).

## Errata and open questions

- The abstract's "13,082,495 million sources" is a typo, and the number does not appear in the body (abstract, p. 1).
- The flag is `inconsistent_ap` (Sect. 2.2, p. 4), `inconsistent_aps` (App. A, p. 31) and `inconsistentAP` (Sect. 2.3.5, p. 7).
- Eq. 3 for $\sigma_{C^*}$ is printed as $+b(G/20)^c$ with $a=3.169\times10^{-3}$ unused; probably $\sigma=a+b(G/20)^c$ (Sect. 2.3.3, p. 6).
- Column names for the distance percentiles and the random-forest index $p$ are not given.
- The text extraction prints "not equal" as a comma; the PDF reads `flags_espucd` ≠ 3 (Sect. 4.1, p. 10).
