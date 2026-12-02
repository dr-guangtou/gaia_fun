# Extended and compact sources

Gaia's instruments and pipelines assume point sources. Galaxies, quasar hosts, close pairs and
marginally resolved objects such as ultra-compact dwarf galaxies (UCDs) and distant globular
clusters violate that assumption, and the violation leaves traces in the astrometric,
photometric and variability statistics. This page lists those traces in DR4, says what changed
since DR3, and gives advice for selecting or rejecting compact extended sources. It is written
for users who select compact stellar systems by their Gaia "excess" statistics, and for anyone
who needs to know how galaxies contaminate a stellar sample.

## In short

- DR4 has no `phot_bp_rp_excess_factor` and no `astrometric_excess_noise_sig`; `ruwe` and
  `astrometric_excess_noise` were redefined and rescaled. Selections tuned on DR2 or DR3 cannot
  be reused unchanged
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Appendix C, p. 43–45;
  [data model, `gaia_source`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)).
- The documented extension indicators are `astrometric_gof_al`, `astrometric_excess_noise`,
  `ipd_frac_high_gof` (new), `ipd_gof_harmonic_amplitude`, `ipd_frac_multi_peak`, the SEAPipe
  `sea_env_flag` (new; 2 and 3 mean an extended primary), and the (BP+RP)/G flux ratio, which
  users must compute themselves.
- The IPD statistics are zero or NaN, and `ruwe` is null, when the astrometry does not come
  from the core solution: check `astrometry_origin` first.
- Extended sources have spurious astrometry: galaxies show parallaxes up to 30 mas and proper
  motions up to 100 mas yr⁻¹
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 3.4, p. 5).
  Quasars and galaxies selected by structure-sensitive statistics have corrected parallaxes too
  negative by typically 100 µas or more
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The on-board detection is designed to minimize the detection of galaxies, yet they are
  detected; extended discs are mostly rejected and compact, bulge-dominated systems survive
  ([SEAPipe summary](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_seapipe/sec_sea_summary/);
  [Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 1–2.2, p. 2–3).
- Extended sources look variable through scan-angle-dependent image parameters; `GALAXY` is a
  common class among spurious variables
  ([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.2–4.4, p. 8–11).

## Why extended sources leave traces

Gaia measures each source in small windows, reads at each transit at a different scan angle.
The image parameter determination (IPD) fits a point-spread function to each window; the core
astrometric solution (AGIS) fits a point-source motion model to all transits; the G-band flux
comes from the PSF fit. An extended source therefore produces:

- a poor IPD fit, which depends on the scan angle when the source is elongated;
- along-scan positions that scatter with scan angle, hence a poor astrometric fit and,
  sometimes, spurious parallax and proper motion;
- a G flux that misses light outside the PSF core, while the BP and RP fluxes integrate a
  larger window, so (BP+RP)/G is larger than for a star of the same colour;
- a G light curve that varies with scan angle.

The first two are stated in the DR4 documentation and papers cited below. For the third, the
DR4 sources say only that galaxies appear about one magnitude fainter in G than quasars of
similar flux because Gaia measures fluxes within its PSF
([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 3.4, p. 5)
and that the (BP+RP)/G ratio is structure-sensitive
([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)); the window
geometry behind it is described for DR3 by Riello et al. (2021). The fourth is shown by
[Gavras et al. (2026)](../references/papers/gavras2026_variability_detection.md) (Sect. 4.2, p. 8–9).

### Angular scales

:::{note}
Our calculation, for orientation: an object of half-light radius $R$ at distance $D$ subtends
$\theta \approx 0.206\,(R/1\,\mathrm{pc})\,(D/1\,\mathrm{Mpc})^{-1}$ arcsec.

| $R$ | $D$ = 4 Mpc | $D$ = 10 Mpc | $D$ = 20 Mpc |
| --- | --- | --- | --- |
| 3 pc (globular cluster) | 0.15″ | 0.06″ | 0.03″ |
| 10 pc (compact UCD) | 0.52″ | 0.21″ | 0.10″ |
| 50 pc (large UCD) | 2.6″ | 1.0″ | 0.52″ |

Gaia's resolution is about 180 mas
([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 4, p. 6),
so UCDs out to about 20 Mpc and globular clusters within a few Mpc are marginally resolved: the
regime in which the indicators below respond, but in which the surface brightness pipeline
(which needs extension in SM relative to AF and at least 20 transits) rarely produces a profile.
:::

## The indicators

| Column | Table | What it measures | DR4 notes |
| --- | --- | --- | --- |
| `astrometric_gof_al` | `gaia_source`, `all_source_astrometry` | Rescaled Gaussianized $\chi^2$ of the along-scan fit, $z_R$; about N(0, 1) for good fits, "values exceeding, say, +3" indicate a bad fit | Recommended over `ruwe` by the data model and by Hernández et al. (2026, Sect. 7.6, p. 33) |
| `astrometric_excess_noise` | same | Rescaled excess noise $\epsilon_R$ (mas): the angular mismatch between the observations and the six-parameter model | Zero when $u\le u_0(G,C)$; for $z_R$ above about 3 to 5 it estimates the angular size of the mismatch (Sect. 7.6, p. 33; Appendix C.2, p. 45) |
| `ruwe` | same | Renormalized unit weight error $u_R$, derived from $z_R$ | Not the DR3 quantity; null for two-parameter solutions and for SEAPipe, crowded-field and NSS astrometry |
| `ipd_frac_high_gof` | `gaia_source` | Percentage of single-peak windows whose IPD fit is "too high", meaning "the source is probably a slightly extended object, or a partially resolved double star" | New in DR4; zero unless the astrometry comes from AGIS |
| `ipd_gof_harmonic_amplitude` | `gaia_source` | Amplitude of the IPD goodness of fit versus scan angle; large for "non-isotropic spatial structure, for example a binary or galaxy" | NaN unless the astrometry comes from AGIS or the crowded-field analysis |
| `ipd_frac_multi_peak` | `gaia_source` | Percentage of windows with more than one peak | Doubles and close pairs |
| `ipd_frac_odd_win` | `gaia_source` | Percentage of transits with truncated windows or multiple gates | A nearby detection, not the source's shape |
| (BP+RP)/G | compute from `phot_bp_mean_flux`, `phot_rp_mean_flux`, `phot_g_mean_flux` | Flux excess of the BP and RP windows over the G PSF flux | No column in DR4; named as structure-sensitive in the known issues |
| `sea_env_flag` | `all_source_astrometry`, `all_source_flags` | SEAPipe verdict: 0 single point source; 1 multiple sources; 2 extended primary; 3 extended primary with companions | New in DR4; see below |
| `sea_power_ratio`, `sea_power_fraction` | `all_source_astrometry` | Aperture flux ratio and the fraction of the larger aperture above the detection threshold in the reconstructed image, "used in determining whether the primary source is extended" | New in DR4 |
| `blended` | `gaia_source` | 0 no blended transit used; 1 only blended; 2 a mix | New in DR4; `blended = 2` is "expected to have a poorer quality" |
| `classprob_dsc_combmod_galaxy` | `gaia_source`, `ap_class` | DSC galaxy probability from BP/RP spectra and astrometry | Six DSC classifiers in DR4; see [galaxy and quasar candidates](galaxy_quasar_candidates.md) |

Definitions are quoted from the DR4 data model pages of
[`gaia_source`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)
and [`all_source_astrometry`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_astrometry.html),
and from [Hernández et al. (2026)](../references/papers/hernandez2026_astrometric_solution.md)
(Sect. 4.3, p. 18; Sect. 7.1–7.3, p. 27–30). The goodness-of-fit quantities are defined in detail
on the [astrometry](../core/astrometry.md) page.

How these behave in the bulk of the catalogue
([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Table 10, p. 28):
the median `astrometric_gof_al` of six-parameter sources is 0.4–0.9 depending on magnitude, the
fraction with $z_R>2$ falls from 36.3% at $G$ = 9–12 to 15.1% at $G=20$, and the mean
`ipd_frac_high_gof` is 0.2–8.0%. Indicator thresholds must therefore depend on magnitude.

## What changed since DR3

| DR3 quantity used for compact sources | DR4 | Source |
| --- | --- | --- |
| `astrometric_excess_noise` ($\epsilon$) | Rescaled $\epsilon_R$, zero when $u \le u_0$; the unscaled $\epsilon$ is only in the epoch astrometry as `agis_source_excess_noise` | Hernández et al. 2026, Appendix C.2, p. 45 |
| `astrometric_excess_noise_sig` ($D$) | Removed; the paper suggests $\max(0, z_R)$, that is `astrometric_gof_al`, instead | Appendix C.2, p. 45; Table C.1, p. 44 |
| `ruwe` | Redefined from $z_R$ with six parameters and pseudocolour | Appendix C.1, p. 44–45 |
| `phot_bp_rp_excess_factor` | Not provided; compute (BP+RP)/G from the fluxes | [data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html) |
| Five- and six-parameter solutions | Six-parameter (`astrometric_params` = 95) or two-parameter (= 3) only | Sect. 7.1, p. 27 |
| Acceptance: $N_{vpu}\ge9$, $\sigma_{5d,max}$ down to 1.2 mas | $N_{vpu}\ge8$, $\sigma_{5d,max}<50$ mas; doubtful solutions flagged `unreliable_astrometry` | Sect. 4.4–4.5, p. 19–20 |
| — | New: `ipd_frac_high_gof`, `sea_env_flag`, `blended`, `astrometry_origin` | Sect. 4.3, p. 18; data model |
| Reference epoch J2016.0 | J2017.5 | [DR4 content](https://www.cosmos.esa.int/web/gaia/dr4) |

:::{warning}
The generous DR4 acceptance admits many poor six-parameter solutions (24% of them carry
`unreliable_astrometry = true`, mostly at $G\gtrsim20$), and two-parameter solutions make up
30.70% of the sources at $G^*=21$
([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.1, p. 27–28).
Faint compact candidates will often have unreliable or missing parallaxes.
:::

## SEAPipe: the source environment analysis

SEAPipe "reconstructs a two-dimensional image in the vicinity of the primary source by combining
its transit observations", segregates the sources in it, and decides whether the primary is
point-like or extended. If the primary is extended, or has no companion, processing stops; if
it is point-like with companions, SEAPipe fits positions, parallaxes, proper motions and fluxes
of all components
([SEAPipe summary](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_seapipe/sec_sea_summary/)).
Its results are in `gaia_source_environment` (217,242,690 rows), and its astrometry replaces the
core solution in `gaia_source` for some sources (`astrometry_origin` =
`gaia_source_environment`). Requiring `sea_env_flag = 0` removes about 576 million sources
([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.6, p. 34).

The DiffuseLightPipe adds `residual_image` (7,036,695 rows): 102 × 102-pixel PSF-subtracted
images around sources that SEAPipe found to be isolated point sources with two-dimensional AF
windows
([diffuse light summary](https://gea.esac.esa.int/archive/documentation/GDR4/Data_processing/chap_seadiffuse/sec_diffuse_summary/)).

Known SEAPipe issues
([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)): 21,584 sources have
zero parallax or proper motion; 942 sources are spurious; the errors of secondary sources are
underestimated; and the `matched` flag is wrongly false for 7,965,000 sources.

## Effects on astrometry and photometry

- **Spurious motions.** Galaxies show spurious parallaxes up to 30 mas and proper motions up to
  100 mas yr⁻¹; quasars with resolved hosts up to 4 mas and about 15 mas yr⁻¹
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 3.4, p. 5).
  A significant parallax or proper motion is therefore weak evidence that an extended source is
  a foreground star.
- **Biased corrected parallaxes.** Quasars with `astrometric_gof_al` > 3 (78,233 sources) have a
  mean corrected parallax of $-14.0\pm0.8$ µas against $+0.6\pm0.2$ µas for the rest, and 52% of
  them are classified as galaxies
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 16).
  Subsets selected by structure-sensitive statistics show offsets of typically 100 µas or more,
  10–20% of a single-source parallax error; the mechanism is not understood
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- **Proximity bias.** Pairs closer than about 4″ have parallax biases up to about 13 µas below 1″
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.5, p. 32).
- **Close pairs.** Sources closer than 0.12″ are treated as duplicates, and 118,920 pairs in
  `gaia_source` are closer than 120 mas
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 4.4, p. 19;
  [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- **Spectra.** Galaxy BP/RP spectra are smeared to a rounder shape
  ([Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md), Fig. 1 caption, p. 2),
  and stellar parameter modules are not meant for extragalactic sources (Sect. 5.1, p. 17–18).
- **Epoch images.** The 113 TB of `epoch_image` could in principle be modelled for galaxies and
  other extended objects, but only with substantial effort on the PSF calibration
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 5.2, p. 23).

## Effects on variability

Galaxies appear variable because of scan-angle-dependent signals tied to the image parameter
determination; of 3756 galaxies flagged variable with `abbe_folded_mag_g_fov` < 0.1, 3069 have
$|$`spearman_g_ipd`$|\ge0.8$. Among `VARIABLE` sources with $|$`phot_g_corr_ipd`$|>0.8$ and a
best class, `GALAXY` is the third class with 742,197 sources
([Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md), Sect. 4.2–4.4, p. 8–11).
See [variability](../core/variability.md) for the correlation diagnostics.

## Contamination by faint red point sources

Faint, red, point-like Galactic sources are the main stellar contaminants of compact-source
searches at high latitude. Ultracool dwarfs lie close to or below the Gaia limit, have noisy BP
fluxes and extreme colours, and some have only two-parameter solutions, so they lack parallax and
proper motion; conversely, 2.5% of the contaminants of a simulated ultracool-dwarf selection are
extragalactic
([Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md), Sect. 2, 8; p. 3–7, 19–22).
Note that "UCD" in that paper means ultracool dwarf, not ultra-compact dwarf galaxy.

## Recommended practice

:::{tip}
Our suggestions for selecting compact extended sources (UCDs, distant globular clusters,
compact galaxies) in DR4. None of these thresholds has been tested here.

1. **Check provenance.** Keep `astrometry_origin = 'all_source_astrometry'` when the IPD
   statistics are needed; note `g_photometry_origin` and `colour_origin` before computing
   colours or flux ratios.
2. **Re-calibrate every cut on DR4.** Build reference samples (spectroscopically confirmed
   UCDs or clusters, foreground stars, background galaxies) and measure the distributions of
   the indicators as functions of $G$ and colour before choosing thresholds.
3. **Replace the DR3 significance.** Use `astrometric_gof_al` where a DR3 selection used
   `astrometric_excess_noise_sig`, and `astrometric_excess_noise` as an angular scale only where
   `astrometric_gof_al` is above about 3.
4. **Rebuild the flux excess.** Compute (`phot_bp_mean_flux` + `phot_rp_mean_flux`) /
   `phot_g_mean_flux` and model its colour dependence on a stellar sample, as Riello et al.
   (2021) did for DR3.
5. **Add the new indicators.** `ipd_frac_high_gof`, `sea_env_flag` (from `all_source_flags`)
   and `blended` are new information not available in DR3.
6. **Treat astrometry with care.** For candidates that are extended to Gaia, a significant
   parallax or proper motion does not prove a foreground star; use the parallax zero point with
   the structure-selection caveat in mind.
:::

A starting query (ours, untested) around a nearby galaxy; replace the centre and radius:

```sql
SELECT gs.source_id, gs.ra, gs.dec, gs.phot_g_mean_mag, gs.bp_rp,
       gs.astrometric_params, gs.astrometry_origin, gs.unreliable_astrometry,
       gs.astrometric_gof_al, gs.astrometric_excess_noise,
       gs.ipd_frac_high_gof, gs.ipd_gof_harmonic_amplitude,
       gs.ipd_frac_multi_peak, gs.ipd_frac_odd_win, gs.blended,
       (gs.phot_bp_mean_flux + gs.phot_rp_mean_flux) / gs.phot_g_mean_flux AS flux_ratio_bp_rp_g,
       gs.classprob_dsc_combmod_galaxy, asf.sea_env_flag
FROM gaiadr4.gaia_source AS gs
JOIN gaiadr4.all_source_flags AS asf USING (source_id)
WHERE DISTANCE(POINT(201.365, -43.019), POINT(gs.ra, gs.dec)) < 1.0
  AND gs.phot_g_mean_mag BETWEEN 17 AND 21
```

## Open questions

- No DR4 paper held locally characterizes how marginally resolved sources (0.1–1″) populate
  `ipd_frac_high_gof`, `sea_env_flag` or the flux ratio. The "Source environment analysis" and
  "Catalogue validation" papers are listed on the
  [DR4 papers page](https://www.cosmos.esa.int/web/gaia/dr4-papers) but are not in the local
  folder.
- The surprising combination of high `ipd_frac_multi_peak` and `ipd_frac_high_gof` with
  $z_R\lesssim-2$ may indicate a problem in the computation of $z_R$
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.3, p. 30).
- The exact meaning of the `sea_power_ratio` and `sea_power_fraction` thresholds that set
  `sea_env_flag` is in Chapter 7 of the documentation and Harrison et al. (2026b), not read yet.

## Sources

- [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md): goodness-of-fit statistics, acceptance, flags.
- [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md): quasar parallax residuals.
- [Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md): spurious astrometry of galaxies, on-board selection.
- [Gavras et al. 2026](../references/papers/gavras2026_variability_detection.md): spurious variability of galaxies.
- [Creevey et al. 2026](../references/papers/creevey2026_astrophysical_parameters.md): BP/RP spectra of galaxies.
- [Sarro et al. 2026](../references/papers/sarro2026_ultracool_dwarfs.md): ultracool dwarfs as contaminants.
- Riello, M., et al. 2021, A&A, 649, A3: DR3 photometric content and the corrected flux excess (see the [bibliography](../references/index.md)).
- DR4 data model: `gaia_source` (Sect. 25.1.1), `all_source_astrometry` (Sect. 25.2.1).
- DR4 documentation, Chapters 7 (SEAPipe) and 8 (diffuse light imaging), read 2026-12-02.
- DR4 known issues: <https://www.cosmos.esa.int/web/gaia/dr4-known-issues>.
