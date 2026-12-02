# Core topics

How good are the basic DR4 measurements, and how should they be selected and corrected? This
section covers the products that every Gaia user meets, star or galaxy: astrometry and its
parallax bias, photometry, spectroscopy, classification and astrophysical parameters,
variability, binaries, crowded fields, and the curated stellar samples. Each page is written from
the DR4 papers and the official documentation; the extragalactic consequences are collected in
the [extragalactic section](../extragalactic/index.md).

::::{grid} 1 1 2 2
:gutter: 3

:::{grid-item-card} Astrometry
:link: astrometry
:link-type: doc

Six- and two-parameter solutions, precision, quality columns, `astrometry_origin`, epoch
astrometry.
:::

:::{grid-item-card} Parallax zero point
:link: parallax_zero_point
:link-type: doc

The tentative bias correction, what remains after it, and how to use quasars to check it.
:::

:::{grid-item-card} Photometry
:link: photometry
:link-type: doc

Zero points and the v3.5 correction, provenance and reliability flags, the missing excess factor,
epoch and synthetic photometry.
:::

:::{grid-item-card} Spectroscopy
:link: spectroscopy
:link-type: doc

RVS mean and epoch spectra, radial velocities, and BP/RP spectra.
:::

:::{grid-item-card} Astrophysical parameters
:link: astrophysical_parameters
:link-type: doc

The Apsis modules, the DSC star–galaxy–quasar classification, and stellar parameters.
:::

:::{grid-item-card} Variability
:link: variability
:link-type: doc

Detection, classification, purity and the spurious signals of the scanning law.
:::

:::{grid-item-card} Non-single stars
:link: non_single_stars
:link-type: doc

Orbits, accelerations, spectroscopic and eclipsing binaries, and their caveats.
:::

:::{grid-item-card} Crowded fields
:link: crowded_fields
:link-type: doc

The dedicated image processing of dense regions and how it enters `gaia_source`.
:::

:::{grid-item-card} Stellar samples
:link: stellar_samples
:link-type: doc

The nearest and brightest stars, ultracool dwarfs, the mass–luminosity sample and other curated
catalogues.
:::
::::

```{toctree}
:hidden:

astrometry
parallax_zero_point
photometry
spectroscopy
astrophysical_parameters
variability
non_single_stars
crowded_fields
stellar_samples
```
