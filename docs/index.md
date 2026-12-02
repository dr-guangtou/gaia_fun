# Gaia DR4 knowledge base

How can Gaia Data Release 4 be used well in research, and what does it offer for galaxies,
quasars and other extragalactic targets? These notes answer that question from the 27 DR4 papers
in A&A and the official Gaia documentation, with every fact traced to its source.

Gaia DR4 was released on 2 December 2026. It covers 66 months of observations, publishes about
2.8 billion sources, of which 2,000,033,276 are in `gaia_source`, and, for the first time, epoch
data for all sources ([release overview](release/overview.md)).

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Start here
:link: start_here
:link-type: doc

What the notes are for, how they are organised, and routes for common questions.
:::

:::{grid-item-card} The release
:link: release/index
:link-type: doc

Overview, all archive tables, data access, and the known issues.
:::

:::{grid-item-card} Core topics
:link: core/index
:link-type: doc

Astrometry, parallax bias, photometry, spectroscopy, classification, variability, binaries,
crowded fields and stellar samples.
:::

:::{grid-item-card} Extragalactic
:link: extragalactic/index
:link-type: doc

Galaxy and quasar candidates, morphology, extended and compact sources, variable AGN, the Local
Group and star clusters.
:::

:::{grid-item-card} References
:link: references/index
:link-type: doc

The bibliography and one note per DR4 paper, with sections and pages.
:::

:::{grid-item-card} Glossary
:link: glossary
:link-type: doc

Gaia acronyms and terms, with the pages that explain them.
:::
::::

## Five facts to check before any DR4 analysis

1. Archive magnitudes need +0.0036 mag in G and +0.0060 mag in $G_{BP}$ to be on the official
   DR4 photometric system ([photometry](core/photometry.md)).
2. Parallaxes are biased by several tens of µas; subtract `tentative_parallax_bias` and read
   [parallax zero point](core/parallax_zero_point.md).
3. `gaia_source` is consolidated from several pipelines; the `*_origin` columns say which one
   supplied each value ([data products](release/data_products.md)).
4. Several DR3 quality columns were removed or redefined (`phot_bp_rp_excess_factor`,
   `astrometric_excess_noise_sig`, `ruwe`) ([astrometry](core/astrometry.md)).
5. Thirty-five known issues were published on release day, among them missing astrometry for
   nearly 3 million binaries ([known issues](release/known_issues.md)).

```{toctree}
:hidden:
:caption: Guide

start_here
release/index
core/index
extragalactic/index
```

```{toctree}
:hidden:
:caption: Reference

references/index
glossary
```

```{toctree}
:hidden:
:caption: Project

SPEC
lessons
todo
```
