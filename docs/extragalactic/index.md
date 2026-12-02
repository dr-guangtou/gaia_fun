# Extragalactic

What does Gaia DR4 offer a user interested in galaxies, quasars and AGN, the Local Group, star
clusters, or compact extended objects? This section collects the extragalactic products and the
advice needed to use them, and the traps that extended sources set for any Gaia selection.

## The products at a glance

| Product | Table | Rows | Page |
| --- | --- | --- | --- |
| Quasar candidates (integrated) | `qso_candidates` | 5,370,820 | [Galaxy and quasar candidates](galaxy_quasar_candidates.md) |
| Galaxy candidates (integrated) | `galaxy_candidates` | 8,120,093 | [Galaxy and quasar candidates](galaxy_quasar_candidates.md) |
| Gaia-CRF4 and its candidates | `gaia_crf4`, `gaia_crf4_external_names`, `frame_rotator_source` | 4,196,349; 25,920,818; 1,883,052 | [Galaxy and quasar candidates](galaxy_quasar_candidates.md) |
| Surface brightness profiles | columns of the two candidate tables | 3,412,904 galaxies; 167,880 hosts | [Galaxy morphology](galaxy_morphology.md) |
| Morphology input lists | `galaxy_morphology_input_list`, `qso_morphology_input_list` | 6,622,629; 4,580,317 | [Galaxy morphology](galaxy_morphology.md) |
| Variable AGN | `vari_agn` | 1,966,371 | [Variable AGN](variable_agn.md) |
| Gravitational-lens search | `grav_lens_*` (seven tables) | see page | [Galaxy and quasar candidates](galaxy_quasar_candidates.md) |
| Magellanic Clouds, M31, M33 members | `lmc_smc_members`, `m31_m33_members` (performance verification) | see page | [Local Group](local_group.md) |
| Star clusters | `cluster_members`, `cluster_means` (expected in 2027) | — | [Star clusters](star_clusters.md) |
| Simulated galaxies, quasars, supernovae | `gum_galaxy`, `gum_qso`, `gum_sn` | 112,938,851; 1,641,164; 4,862 | — |

Row counts are from the [DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4) (read
2026-12-02) and the cited papers. The simulated `gum_*` tables come from the Gaia Universe Model
and contain no observed sources.

```{figure} ../../figures/flowcharts/extragalactic_table_selection.png
:alt: Flowchart from an extragalactic question to the DR4 tables: quasars and AGN lead to qso_candidates, gaia_crf4 and vari_agn; unresolved galaxies to galaxy_candidates; compact objects to gaia_source with sea_env_flag and fit statistics; the Local Group to the membership and crowded-field tables; lensed quasars to the grav_lens tables. All paths end in a list of checks to make before any selection.
:width: 100%

Which DR4 tables answer an extragalactic question, with the checks to make before any selection.
The purer-query counts are from Chapter 17 of the DR4 documentation; the other numbers are row
counts from the DR4 content page; the checks summarise the [known issues](../release/known_issues.md)
and the [photometry](../core/photometry.md) page. Source:
`scripts/flowcharts/extragalactic_table_selection.tex`.
```

## Where to start

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Galaxy and quasar candidates
:link: galaxy_quasar_candidates
:link-type: doc

How the two integrated tables were built, their columns, redshifts, purer samples, Gaia-CRF4
and the lens search.
:::

:::{grid-item-card} Galaxy and quasar-host morphology
:link: galaxy_morphology
:link-type: doc

Sérsic, de Vaucouleurs and bulge-plus-disc fits from one-dimensional windows; flags and limits.
:::

:::{grid-item-card} Extended and compact sources
:link: extended_sources
:link-type: doc

How galaxies, ultra-compact dwarfs and distant clusters show up in the Gaia statistics, and what
changed since DR3.
:::

:::{grid-item-card} Variable AGN
:link: variable_agn
:link-type: doc

The second Gaia catalogue of variable AGN: method, completeness, purity and overlaps.
:::

:::{grid-item-card} Local Group
:link: local_group
:link-type: doc

Members, astrometry and systematics in the Magellanic Clouds, M31 and M33.
:::

:::{grid-item-card} Star clusters
:link: star_clusters
:link-type: doc

Open and globular clusters: detection, members and caveats.
:::
::::

## Five things to know first

1. The candidate tables are complete rather than pure; use the documented purer queries or the
   module flags ([galaxy and quasar candidates](galaxy_quasar_candidates.md)).
2. Gaia-CRF4 contains a galaxy and extended-source component; quasar and galaxy subsets selected
   by structure-sensitive statistics have biased corrected parallaxes
   ([extended and compact sources](extended_sources.md)).
3. Extended sources show spurious parallaxes, proper motions and variability; do not reject a
   galaxy candidate on those alone.
4. DR3 selection columns changed: no `phot_bp_rp_excess_factor`, no
   `astrometric_excess_noise_sig`, redefined `ruwe` and `astrometric_excess_noise`.
5. Several extragalactic DR4 papers are not in the local folder: the Gaia-CRF4 paper (expected in
   2027), the extragalactic classification performance paper (Jamal & Bailer-Jones 2026), the
   lensed-quasar time delays, the quasar proper-motion patterns and the LMC geometry papers
   ([bibliography](../references/index.md)).

```{toctree}
:hidden:

galaxy_quasar_candidates
galaxy_morphology
extended_sources
variable_agn
local_group
star_clusters
```
