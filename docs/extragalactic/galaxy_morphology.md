# Galaxy and quasar-host morphology

Gaia DR4 fits surface brightness profiles to about 3.4 million galaxies and to the host galaxies
of about 168 thousand quasars, using the one-dimensional windows that Gaia collects at many scan
angles. This page explains what was fitted, where the parameters are, how reliable they are, and
what they mean physically. It is for users who want sizes, shapes or Sérsic indices of nearby
galaxies, or who need to know whether a compact source looks extended to Gaia.

## In short

- The profiles are columns of `galaxy_candidates` (Sérsic, de Vaucouleurs, and de Vaucouleurs
  bulge plus exponential disc) and of `qso_candidates` (exponential nucleus plus Sérsic host);
  there is no separate morphology table
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 5, p. 7–8).
- 3,412,904 galaxies have a converged de Vaucouleurs fit; the Sérsic fit converged for 84% and the
  bulge-plus-disc fit for 78%. Of 350,108 quasars analysed, 167,880 have a securely detected host
  (Sect. 6, p. 8).
- The models are not convolved with the PSF, and only data within 2.5″ of the centre are used,
  which is less than one effective radius for most galaxies: the fit describes the inner part of
  the light, often the bulge (Sect. 4, p. 5–6; Sect. 7.2, p. 9–10).
- Gaia sees mainly compact, bulge-dominated galaxies: the on-board detection rejects most
  extended discs, and a change of on-board parameters at OBMT revolution 3750.56 cut the
  observation rate of extended sources sharply (Sect. 1–2.2, p. 2–3).
- Use only fits with flag 0 or 1; flags 2 and 3 mean no parameters
  ([data model, `galaxy_candidates`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_galaxy_candidates.html)).
- Compared with DR3 there are about three times as many galaxies and hosts, and the DR4 Sérsic
  indices and radii are smaller because the model pixel is four times smaller
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 7.1, p. 8–9; Sect. 9, p. 11).

## How the profiles are measured

Gaia does not take images of most sources. For every transit it reads a small window of pixels
around each source: in the Sky Mapper (SM) a two-dimensional window binned to one dimension,
and in the nine Astrometric Field (AF) CCDs a one-dimensional strip along the scan. Over five
years a source is crossed at many scan angles, so the set of one-dimensional profiles is a
Radon transform of the source image. The pipeline stacks the windows by scan angle into
sinograms and fits two-dimensional models to them
([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 2, 4.2, p. 2–7).

```{figure} ../../figures/flowcharts/surface_brightness_pipeline.png
:alt: Flowchart of the DR4 surface brightness pipeline, from the galaxy and quasar input lists through source filtering, pre-treatment, the Radon transform, the two fitting phases and post-processing to the galaxy_candidates and qso_candidates tables.
:width: 100%

The DR4 surface brightness pipeline, drawn from Ducourant et al. (2026), Sects. 2–6. Source:
`scripts/flowcharts/surface_brightness_pipeline.tex`.
```

Key choices (all from Ducourant et al. 2026):

| Step | Choice | Source |
| --- | --- | --- |
| Input | 6,622,629 galaxy candidates (HDBSCAN plus SVM on Gaia DR3 and AllWISE, galaxy score > 98%) and 4,580,317 quasar candidates from literature catalogues | Sect. 3.1–3.2, p. 3–4 |
| Filtering | At least 20 transits covering at least 80% of the source surface; quasars must show extension in SM relative to AF (Eq. 1) | Sect. 3.3, p. 4–5 |
| Models | Galaxies: free Sérsic; de Vaucouleurs; de Vaucouleurs bulge plus exponential disc (new in DR4). Quasars: exponential nucleus with $r_d=32.65$ mas plus Sérsic host. No PSF convolution | Sect. 4–4.1, p. 5–7 |
| Fit | Phase 1, global exploration on two sinograms with 58.933 mas pixels; Phase 2, new in DR4, Newton-type least squares on ten sinograms with 14.733 mas pixels | Sect. 4.2–4.3, p. 7 |
| Domain | $R_e$ from 30 to 400,000 mas; Sérsic index 0.1–12 | Table 1, p. 8 |

## The columns

In `galaxy_candidates`
([data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_galaxy_candidates.html)),
each profile has its own set, each with an `_error` column:

| Profile | Columns |
| --- | --- |
| Sérsic | `radius_sersic`, `n_sersic`, `ellipticity_sersic`, `posangle_sersic`, `intensity_sersic`, `l2_sersic`, `flags_sersic` |
| de Vaucouleurs | `radius_de_vaucouleurs`, `ellipticity_de_vaucouleurs`, `posangle_de_vaucouleurs`, `intensity_de_vaucouleurs`, `l2_de_vaucouleurs`, `flags_de_vaucouleurs` |
| Bulge plus disc | `radius_bulge_combined`, `intensity_bulge_combined`, `radius_disc_combined`, `intensity_disc_combined`, `ellipticity_combined`, `posangle_combined`, `l2_combined`, `flags_combined` |
| Data used | `n_transits_af`, `n_transits_sm`, `angular_coverage_af`, `angular_coverage_sm` |

Units and definitions from the data model:

- `radius_*` is the effective radius containing half of the total luminosity, in mas.
- `ellipticity_*` is $1-b/a$.
- `posangle_*` is measured from the celestial north pole, in degrees.
- `intensity_*` is the intensity at the effective radius, in e⁻ pix⁻¹ s⁻¹ for a pixel of 14.733 mas.
- `l2_*` is the mean squared error between the integrated flux of the observed SM and AF samples
  and that of the synthetic samples.
- `angular_coverage_*` is the fraction of the source surface covered by the union of the windows
  over all transit angles.

`qso_candidates`
([data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_qso_candidates.html))
has `intensity_quasar`, `intensity_hostgalaxy`, `radius_hostgalaxy`, `n_sersic`,
`ellipticity_hostgalaxy`, `posangle_hostgalaxy` (each with `_error`), `host_galaxy_detected`,
`l2_norm` and `host_galaxy_flag`.

### Flags

| Value | `flags_sersic`, `flags_de_vaucouleurs`, `flags_combined` | `host_galaxy_flag` |
| --- | --- | --- |
| 0 | Optimal, no problem | Reliable; host detected |
| 1 | Good parameters, but a neighbour enters the SM window at < 2.3″ and may perturb the solution | Probably reliable, secondary source within 2.3″; host detected |
| 2 | Not reliable: no convergence, parameters at the bounds, or parameters smaller than their errors; parameters not given | Not reliable, low S/N at the effective radius; no host |
| 3 | Not reliable, low S/N at the effective radius; parameters not given | Not reliable, no convergence or parameters at bounds; no host |
| 4 | — | No spatial extension in the AF/SM windows; not analysed |

Sources: data model pages of
[`galaxy_candidates`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_galaxy_candidates.html)
and [`qso_candidates`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_extra--galactic/ssec_dm_qso_candidates.html).

## What the results look like

- Sérsic indices peak at 3.5–4.0 for galaxies and, in DR4, also for quasar hosts (DR3 hosts
  peaked at 0.8). Effective radii peak near 1100 mas and axis ratios near 0.8
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 6, p. 8).
- For 168,000 galaxies and 9,000 hosts with SDSS DR18 spectroscopic redshifts and $n\approx4$,
  the effective radii peak near 4 kpc and range from 1 to 10 kpc (Sect. 6, p. 8; Fig. 8, p. 10).
- The input galaxies have a redshift distribution peaking at 0.12 (abstract, p. 1). Their
  magnitudes are about one magnitude fainter than those of quasars at the same total flux because
  Gaia measures flux within its PSF (Sect. 3.4, p. 5).
- DR3 and DR4 agree in axis ratio and position angle for about 10,000 common hosts and 600,000
  common galaxies, and in the de Vaucouleurs fits (Sect. 7.1, p. 8–9).

:::{note}
Our inference: an effective radius of 1100 mas with a 2.5″ fitting radius means that the
profile is constrained over about two effective radii at best. For larger galaxies the
parameters describe the central light concentration rather than the whole galaxy, as the
paper says. Compare with ground-based or HST photometry before using Gaia radii as total sizes.
:::

## Caveats

- **No PSF convolution.** The effective radius and Sérsic index may be biased by PSF smearing,
  especially for $R_e$ near Gaia's resolution of about 180 mas
  ([Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), Sect. 4, p. 5–6).
- **Position-angle pile-up.** Position angles cluster near 90° for nearly round sources, a feature
  of the forward model (Sect. 6, p. 8; Sect. 7.2, p. 10).
- **Selection.** The on-board video processing favours compact, bulge-dominated systems and
  rejects most extended discs; after OBMT revolution 3750.56 extended sources were observed far
  less often (Sect. 1–2.2, p. 2–3; Fig. 2). The galaxy sample is therefore not representative
  of the galaxy population at its magnitudes.
- **Neighbours.** Flag 1 marks a neighbour within 2.3″; the windows of a close pair overlap, and
  the fit may describe the pair.
- **"Featured" versus "selected" hosts.** The surface brightness module selected 350,108 quasar
  candidates, but 2,907,152 rows of `qso_candidates` carry host parameters
  ([Sect. 17.2.3](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu3qso/sec_cu3qso_qso/ssec_cu3qso_qso_account.html)).
  Use `host_galaxy_flag` to select the analysed sample.

## Recommended practice

The paper's queries (Appendix A, p. 13) contain errors (schema `gaiadr3`, column `flag_sersic`),
recorded in the [paper note](../references/papers/ducourant2026_surface_brightness.md). The
corrected form of a query for reliable Sérsic fits is:

```sql
SELECT source_id, radius_sersic, radius_sersic_error, n_sersic, n_sersic_error,
       ellipticity_sersic, posangle_sersic, flags_sersic
FROM gaiadr4.galaxy_candidates
WHERE flags_sersic IN (0, 1)
```

Quasars with a detected host:

```sql
SELECT source_id, radius_hostgalaxy, n_sersic, intensity_hostgalaxy, intensity_quasar,
       host_galaxy_flag
FROM gaiadr4.qso_candidates
WHERE host_galaxy_detected = 'True'
  AND host_galaxy_flag IN (0, 1)
```

:::{tip}
Our suggestions:

- Prefer flag 0 when a neighbour could bias the science (for example, size–luminosity relations).
- Use the de Vaucouleurs fit when a model is needed for every galaxy (it converged for all
  3,412,904), and the Sérsic fit when the profile shape matters.
- Require `n_transits_af` and `angular_coverage_af` well above the pipeline minimum (20 transits,
  80%) for the best-constrained shapes. The best thresholds have not been tested here.
- The ratio `intensity_hostgalaxy` / `intensity_quasar` compares the host intensity at its
  effective radius with the nucleus intensity at its centre; it is not a flux ratio.
:::

## Open questions

- How the pipeline's radii compare with PSF-convolved fits from deep imaging (Legacy Surveys, HSC)
  for galaxies of 0.2–2″ is not shown in the paper. Such a comparison would calibrate Gaia sizes
  for compact galaxies.
- The meaning of `host_galaxy_flag` values in the paper's query A.1.3 (`< 6`) is unclear, since
  the data model defines 0–4 only.

## Sources

- [Ducourant et al. 2026](../references/papers/ducourant2026_surface_brightness.md), the pipeline paper.
- DR4 documentation, Chapter 13, Surface brightness profiles of extragalactic sources:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4eo/> (read 2026-12-02).
- DR4 documentation, Sect. 17.2.3, accountability of `qso_candidates`.
- DR4 data model, `galaxy_candidates` and `qso_candidates` (Sect. 25.9).
