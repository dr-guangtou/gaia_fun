# Parallax zero point

How do I correct DR4 parallaxes for their bias, how large is the systematic error that remains,
and how should I compute the uncertainty of a sample mean parallax? This page is for anyone who
uses DR4 parallaxes for distances, absolute magnitudes, cluster or galaxy distances, or as a null
test with quasars. The "zero point" is the bias $Z$, the amount by which a parallax is systematically
too small; DR4 calls it the parallax bias.

## In short

- DR4 parallaxes are biased by several tens of µas. For G* ≤ 20 the mean bias is $-55$ µas with a
  standard deviation of 8.6 µas ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.1, p. 14).
- The correction is published: the corrected parallax is `parallax - tentative_parallax_bias`
  (both in mas); the column is in `gaia_source` and `all_source_astrometry`
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 1, p. 2;
  [official page](https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction)).
- The bias depends on magnitude, colour and position. The model `CY31` has 160 parameters and
  uses `nu_eff_used_in_astrometry` as colour, not `pseudocolour`
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 3.1, p. 5; Sect. 5.2, p. 12).
- For a single source the random error dominates for most of the magnitude range, so $\sigma_\varpi$
  inflated by $\eta\simeq1.07$ is usually enough. For samples the systematic error does not average
  down with $N$ and needs the covariance recipe below
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 17).
- After correction, residual systematics are about 2.3 µas on scales above 5° and larger on small
  scales; small-scale ("waffle") variations are not corrected and can exceed 10 µas for faint sources
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 15–16; abstract, p. 1).
- Quasar and Local Group checks agree with expectation to within a few µas, with differences up to
  +9.7 µas (M31) ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Table 6, p. 17).
- Quasars or galaxies selected by structure-sensitive statistics show strongly negative corrected
  parallaxes, typically by 100 µas or more ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)).
- The authors call the recipe tentative and suggest a more targeted bias estimate where possible
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 7, p. 17).

## How the correction is made

The bias function is fitted in one least-squares solution to quasars (absolute bias, true parallax
assumed 0), resolved binaries, globular clusters and open clusters (relative bias)
([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 2.2, p. 3–4). The model is an outer product of basis functions:

```{math}
Z=\sum_{i=0}^{7}g_i(G^*)\Big[\sum_{l=0}^{3}\sum_{m=-l}^{l}x_{i0lm}\,y_l^m(\alpha,\delta)
+c_1(\tilde\nu_{\rm eff})\sum_{l=0}^{1}\sum_{m=-l}^{l}x_{i1lm}\,y_l^m(\alpha,\delta)\Big]
```

| Ingredient | Definition | Source |
| --- | --- | --- |
| Magnitude basis $g_i$ | Piecewise-linear B-splines with knots at G* = 11, 12.4, 13, 14, 16, 18, 20, 21 mag; constant outside | Eq. 3 and 25, p. 2 and 10; Sect. 4.1, p. 7 |
| Colour basis $c_1$ | $(X-1.49)/0.30$ with $X=\tilde\nu_{\rm eff}$ clamped to 1.08–1.90 µm⁻¹ | Eqs. 4–5, p. 3 |
| Position basis $y_l^m$ | Real spherical harmonics in equatorial coordinates; degree up to 3 (colour-independent) and 1 (colour term) | App. A, p. 19 |
| Colour variable | `nu_eff_used_in_astrometry`; `pseudocolour` is not used because it is noisy and correlated with the parallax for faint sources | Sect. 3.1, p. 5 |
| Magnitude variable G* | `phot_g_mean_mag` (with `unreliable_g` false), else `raw_g_mean_mag` | Sect. 3.1, p. 4–5 |

All page references in the table are to [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md).
DR4 has a six-parameter solution for every source, so a single function replaces the DR3 pair for
five- and six-parameter solutions (Sect. 3.1, p. 5). The coefficient values are not printed in the paper;
the official page provides Python code and the coefficients with their covariance matrix
([official page](https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction)).

## How large is the bias

| G* | Mean bias (µas) | Random error (µas) | Systematic error (µas) | Formal error of $Z$ (µas) |
| --- | --- | --- | --- | --- |
| ≤ 13 | $-60$ | 9 | 2.0–4.8 | 1.4 |
| 16 | $-56$ | 32 | 2.0–4.8 | 1.3 |
| 18 | $-48$ | 95 | 2.1–4.9 | 1.3 |
| 19 | $-40$ | 180 | 2.8–5.8 | 1.1 |
| 20 | $-32$ | 400 | 5.7–10.7 | 1.6 |
| 21 | $-37$ | 2100 | 12.7–23.6 | 6.9 |

The table is selected rows of Table 5 ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), p. 16). The lower systematic value is for
$|\beta|\gtrsim45^\circ$ (ecliptic latitude), the higher for $|\beta|\lesssim45^\circ$. The sky-averaged bias at
mid-colour varies between $-62$ and $-40$ µas with magnitude, and position or colour add about 5 µas RMS at fixed magnitude
(Sect. 6.1 and 8, p. 14 and 17).

The bias exceeds the random error for most sources brighter than G ≃ 17 (Sect. 1, p. 2). It is larger in
absolute value than in DR3: the median parallax of about 30 000 quasars brighter than G = 18 was
$-29$ µas in DR3 and is about $-55$ µas in DR4 (Sect. 1, p. 1–2). The authors attribute at least part of the
shift of $-25$ to $-30$ µas to omitting the basic-angle coefficient $\delta C_{1,0}$ in the DR4 calibration (Sect. 6.1, p. 14).

## Validity range and where it is not defined

- The recipe provides a value for every source with a parallax from the core astrometric solution
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 1, p. 2). The paper states no separate limit in ecliptic latitude.
- Magnitude: $Z$ is constant for G* ≤ 11 and G* ≥ 21 as a safe extrapolation. The data are scant below
  G ≃ 8 and there is essentially no useful data beyond 21 mag (Sect. 4.1, p. 7).
- Colour: $\tilde\nu_{\rm eff}$ is clamped to 1.08–1.90 µm⁻¹, so the bias is frozen at the edge values for redder
  or bluer sources (Eq. 5, p. 3).
- The correction is not defined for sources without a core-astrometry parallax. Our inference: the column is
  null there, and about 3 million non-single-star sources lack a parallax in `gaia_source`
  ([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)); check the NSS tables for those.
- High-amplitude variables cannot be treated consistently, because the astrometric calibration ignores
  photometric variability (Sect. 3.1, p. 4).

## Uncertainty of a sample mean

For one source, the total error is dominated by the random term at almost all magnitudes, and the formal
error of $Z$ and the systematic term are "generally negligible, except possibly for the brightest sources"
([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 17).
For a weighted mean $\langle\varpi-Z\rangle=\sum_iw_i(\varpi_i-Z_i)$ with $\sum_iw_i=1$ the paper proposes
(Sect. 6.3, p. 17):

```{math}
\sigma^2_{{\rm tot},N}=w'Vw=\sigma^2_{{\rm ran},N}+\sigma^2_{{\rm sys},N},\qquad V=V_{\rm ran}+V_{\rm sys}
```

- $V_{\rm ran}$ is diagonal with $\eta^2\sigma_\varpi^2$. The default is $\eta\simeq1.07$, "as indicated by the quasars";
  the published $\sigma_\varpi$ are typically underestimated by at least 5% (Sect. 3.3, p. 6).
- $V_{\rm sys}$ has elements $S_A(i)S_A(j)A(\theta_{ij})+S_B(i)S_B(j)B(\theta_{ij})$ (Eq. E.14, p. 31), with
  $\theta_{ij}$ the angular separation in degrees and:

```{math}
A(\theta)=0.12P_4+0.18P_5+0.70P_9\,e^{-\theta/20^\circ},\qquad B(\theta)=J_0(6.37\,\theta)\,e^{-\theta/10^\circ}
```

| Quantity | Definition (µas²) | Source |
| --- | --- | --- |
| $V_A(0,G^*)$ | $\sqrt{11.0^2+10^{1.4(G^*-17.96)}}$ | Eq. E.5, p. 30 |
| $V_B(0,G^*)$ | $\sqrt{3.0^2+10^{1.4(G^*-17.9)}}$ | Eq. E.8, p. 31 |
| $D_A(\beta)$ | 1.4 for $\lvert\beta\rvert<45^\circ$, 0.1 otherwise | Eq. E.6, p. 30 |
| $D_B(\beta)$ | 2.5 for $\lvert\beta\rvert<45^\circ$, 1 otherwise | Eq. E.9, p. 31 |
| $S_A$, $S_B$ | $\sqrt{D_AV_A}$, $\sqrt{D_BV_B}$ | Eqs. E.10–E.11, p. 31 |

$A$ describes large-scale structure (degrees 4 to about 13) seen in quasars; $B$ describes the roughly
1° pattern seen in the Magellanic Clouds (App. E, p. 29–31, [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md)). The formal covariance of $Z$ is not
added, because it is included in $V_{\rm sys}$ by construction (Sect. 6.3, p. 17).
The error model is uncertain in four places: the factor 0.1 in $D_A$, the factor 2.5 in $D_B$, the
transition near $|\beta|=45^\circ$ and the extrapolation to bright magnitudes (App. E, p. 31).

:::{tip}
Our suggestion: for a sample that covers a small patch of sky, such as a cluster or a dwarf galaxy, $\sigma_{{\rm sys},N}$
stays near the single-source value, so do not quote $\sigma_{\rm ran}/\sqrt{N}$ alone. For the LMC and SMC the random term
is at most 0.1 µas and the total is about 1.0 µas (Table 6, p. 17).
:::

## Quasar and Local Group checks

Residual systematics were measured on the data that also built the model, and on samples held out of the fit.

| Test | Result | Source |
| --- | --- | --- |
| Quasars with G* ≤ 20, 5° smoothing | Mean corrected parallax $-0.3$ µas, standard deviation 3.5 µas, about 2.3 µas after removing noise; uncorrected mean $-46$ µas and RMS 7.7 µas | Sect. 6.3, p. 15–16 |
| LMC and SMC, 0.1° smoothing, 18 ≤ G* ≤ 20 | Residual standard deviation 2.9 and 2.7 µas | Sect. 6.3, p. 16 |
| Stability of the fit | Eight variations change $Z$ by 1.2–4.3 µas RMS | Sect. 6.2, p. 14–15 |

Table 6 ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), p. 17) compares the mean corrected parallax with literature distances, in µas:

| Galaxy | Mean corrected | Literature | Difference | $\sigma_{{\rm tot},N}$ |
| --- | --- | --- | --- | --- |
| LMC | +21.9 | 20.2 | +1.7 | 1.0 |
| SMC | +19.6 | 16.0 | +3.6 | 1.0 |
| Sculptor | +14.8 | 11.9 | +2.9 | 5.1 |
| Fornax | +15.3 | 7.2 | +8.1 | 2.1 |
| M31 | +11.0 | 1.3 | +9.7 | 4.9 |
| M33 | −0.3 | 1.2 | −1.5 | 5.5 |

The differences exceed $3\sigma_{{\rm tot},N}$ for the SMC and Fornax and are mostly positive, so the error
model may still underestimate the systematics (Sect. 6.3, p. 17). See [Local Group](../extragalactic/local_group.md).

## Caveats

:::{warning}
Quasars and galaxies selected by structure-sensitive statistics (`astrometric_gof_al`, the (BP+RP)/G flux
ratio, `sea_env_flag`, `host_galaxy_detected`) show corrected parallaxes significantly negative, typically by
100 µas or more, for subsets of Gaia-CRF4 and other quasar and galaxy samples
([DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues)). Do not use such subsets as a zero-point test.
:::

The paper sees a milder form of the same effect: the 78 233 quasars with `astrometric_gof_al` > 3 have
$\langle\varpi-Z\rangle=-14.0\pm0.8$ µas against $+0.6\pm0.2$ µas for the rest; 52% of the former are classified as
galaxies against 1% (Sect. 6.3, p. 16). See [Galaxy and quasar candidates](../extragalactic/galaxy_quasar_candidates.md).

- Small-scale variations (below about 10°, with a roughly 1° pattern) are not corrected and can exceed 10 µas
  for sources fainter than 19 mag (abstract, p. 1; Sect. 8, p. 17).
- Proximity bias: pairs closer than about 5 arcsec have parallax differences biased by up to about 15 µas
  (App. B.6, p. 23).
- Requiring `astrometric_gof_al` < 3 shifts $Z$ by about +0.8 µas, so corrected parallaxes may be too large by
  about 0.8 µas or more (Sect. 6.2–6.3, p. 15–17).
- Faint blue sources (G* > 18, $\tilde\nu_{\rm eff}\gtrsim1.7$ µm⁻¹) show a downward trend in the Magellanic
  Clouds that the model does not describe (Sect. 4.2, p. 8–9).
- The formal uncertainties assume the model is true (Sect. 2.3, p. 4). The authors suggest alternatives where
  possible, for example fitting the bias inside an absolute-magnitude or period–luminosity calibration (Sect. 8, p. 17).

Page references in this list are to [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md).
Related release-wide issues are on [Known issues](../release/known_issues.md).

## Recommended practice

Apply the correction as documented:

```sql
SELECT source_id, parallax, tentative_parallax_bias,
       parallax - tentative_parallax_bias AS parallax_corrected
FROM gaiadr4.gaia_source
WHERE parallax IS NOT NULL
```

The query is our composition from the statement that the corrected parallax is `parallax - tentative_parallax_bias`
([official page](https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction)). The paper's fit used the
quality conditions below, which are a reasonable definition of good astrometry but not a user recommendation
(Eq. 21, p. 6). The PDF prints `astro_pipline`; we corrected it to the data-model column
`astro_pipeline` (`all_source_astrometry`). `astrometric_params` is a data-model column as printed.

```text
G* < 22 & astro_pipeline = 3 & astrometric_params = 95 &
quality_flag = 0 & unreliable_astrometry = false
```

:::{tip}
Our suggestion: (1) inflate $\sigma_\varpi$ by $\eta\simeq1.07$; (2) for any mean, fit or distance calibration
over many stars, build $V_{\rm sys}$ from Eq. E.14 and use Eq. 26 instead of $N^{-1/2}$ scaling; (3) check
the sensitivity of your result by repeating it with and without `tentative_parallax_bias`; (4) do not
validate against quasar or galaxy samples selected by `astrometric_gof_al` or `host_galaxy_detected`.
:::

## Open questions

- The paper does not say whether the main archive tables carry an uncertainty column for the bias. The nearest-star
  catalogue lists `tentative_parallax_bias_error`
  ([Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md), Table A.5, p. 36–37).
- The paper gives no validity limit in ecliptic latitude, and its own error model is uncertain at the transition
  near $|\beta|=45^\circ$.
- The cause of the quasar dependence on `astrometric_gof_al` is not explained
  ([Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md), Sect. 6.3, p. 16).
- The G* used in the paper differs from `phot_g_mean_mag` by 0.00356 mag on average (Data availability, p. 18–19).

## Sources

- [Lindegren et al. 2026](../references/papers/lindegren2026_parallax_bias.md): the recipe, error model and checks.
- [Kervella et al. 2026](../references/papers/kervella2026_nearest_stars.md): applying the bias at epoch level.
- [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md): the DR4 astrometric solution.
- [DR4 parallax bias correction](https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction): official page and code.
- [DR4 known issues](https://www.cosmos.esa.int/web/gaia/dr4-known-issues): structure-selected quasars and galaxies.
