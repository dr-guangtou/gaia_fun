# Lindegren et al. 2026: parallax bias recipe

| Item | Value |
| --- | --- |
| Citation | Lindegren, L., Torra, F., Ramos-Lerate, M., et al. 2026, A&A, in press (proof dated 14 September 2026) |
| Title | Gaia Data Release 4. A tentative recipe for the parallax bias versus magnitude, colour, and position |
| DOI | [10.1051/0004-6361/202661211](https://doi.org/10.1051/0004-6361/202661211) |
| Local copy | `aa61211-26.pdf`, 32 pages |
| Bibliography key | `lindegren2026_parallax_bias` |
| Topics | Parallax zero point, systematic errors, quasars, Magellanic Clouds |
| Used on | [Parallax zero point](../../core/parallax_zero_point.md), [Galaxy and quasar candidates](../../extragalactic/galaxy_quasar_candidates.md), [Local Group](../../extragalactic/local_group.md) |

## What the paper delivers

DR4 provides parallaxes for 1835 million sources, and they are biased by several tens of µas
(abstract, p. 1). The paper fits a bias function $Z(G,\nu_{\rm eff},\alpha,\delta)$ to clean samples
of quasars, resolved binaries, globular clusters and open clusters. The adopted model, `CY31`,
has 160 free parameters (Sect. 5.2, p. 12). The sky-averaged bias at mid-colour varies between
$-62$ and $-40$ µas with magnitude. For G* ≤ 20 the bias has mean $-55$ µas and standard
deviation 8.6 µas (Sect. 6.1, p. 14). The estimate is published as the archive column
`tentative_parallax_bias`, and Python code is provided (abstract, p. 1; Sect. 8, p. 18). The
authors call the recipe "tentative" and not definitive (Sect. 7, p. 17).

## Data products

| Table | Content | Source |
| --- | --- | --- |
| `gaiadr4.gaia_source` and `gaiadr4.all_source_astrometry` | Column `tentative_parallax_bias` (mas) for all sources with a core-astrometry parallax; `parallax` stays uncorrected | Sect. 1, p. 2; Sect. 8, p. 18 |
| `all_source_astrometry` | `nu_eff_used_in_astrometry` (the colour used by the recipe), `pseudocolour`, `raw_g_mean_mag` | Sect. 3.1, p. 4–5 |
| `all_source_photometry` | `phot_g_mean_mag`, `unreliable_g`, `nu_eff` (used only for validation) | Sect. 3.1, p. 4–5 |
| `gaiadr4.gaia_crf4` | Gaia-CRF4 quasars; flag `in_crf4`; `source_category` has Bit 3 set for the 1 888 148-source QSO sample used here | Sect. 3.2, p. 5 |
| ESA web page `dr4-parallax-bias-correction` | Python scripts for `CY31` and the provisional `HX30`, with formal (co)variances; the 160 coefficients and their covariance in machine-readable form | Sect. 1, p. 2–3; footnote 9, p. 13 |
| CDS Tables 7–11 | Source lists for QSO, BIN, GC and OC with accepted flags and G*; one row per cluster with its CY31 mean corrected parallax; Galactic scale lengths per HEALPix pixel | Data availability, p. 18 |

The paper also releases a catalogue of 2 242 207 physical pairs with separations from 0.5 to
446 arcsec (App. B.7, p. 24; the abstract says 0.5 to 500 arcsec). The coefficient values are
not printed in the paper; only Fig. 10 (p. 13) shows them. No `*_error` column for the bias is
mentioned in this paper.

## Method

- **Functional form.** The corrected parallax is $\varpi^{\rm corr}=\varpi-Z$ (Eq. 1, p. 2). The model is an outer product of basis functions (Eq. 6, p. 3):

```{math}
Z=\sum_{i=0}^{I-1}\sum_{j=0}^{J-1}\sum_{l=0}^{l_{\max}(j)}\sum_{m=-l}^{l}
x_{ijlm}\,g_i(G^*)\,c_j(\tilde\nu_{\rm eff})\,y_l^m(\alpha,\delta)
```

- **Adopted model `CY31`.** $I=8$ magnitude functions, $J=2$ colour functions (constant and
  linear), $l_{\max}(0)=3$ (16 harmonics) and $l_{\max}(1)=1$ (4 harmonics), so
  $K=8\times(16+4)=160$ (Sect. 5.2, p. 12).
- **Magnitude.** Continuous piecewise-linear B-splines (Eq. 3, p. 2). Knots
  $\gamma_i = 11, 12.4, 13, 14, 16, 18, 20, 21$ mag (Eq. 25, p. 10). The first and last functions are
  constant outside the knots, so $Z$ is constant for G* ≤ 11 and G* ≥ 21 (Sect. 4.1, p. 7). The knots at
  13 and 16 mag follow the window-class changes (Sect. 4.1, p. 7).
- **Colour.** $c_j=\big((X-1.49)/0.30\big)^j$ with $X=\nu_{\rm eff}$ clamped to
  $[1.08, 1.90]\ \mu{\rm m}^{-1}$ (Eqs. 4–5, p. 3). Only a linear term is warranted (Sect. 4.2, p. 9).
- **Colour variable.** $\tilde\nu_{\rm eff}$ = `nu_eff_used_in_astrometry`, not `pseudocolour`, because
  the pseudocolour is noisy for faint sources and correlated with the parallax (Sect. 3.1, p. 5).
  DR4 has a six-parameter solution for every source, so one function replaces the DR3 pair $Z_5$ and
  $Z_6$ (Sect. 3.1, p. 5).
- **Magnitude variable.** G* is `phot_g_mean_mag` for 99.4% of sources (with `unreliable_g` false),
  otherwise `raw_g_mean_mag` (Sect. 3.1, p. 4–5).
- **Position.** Real spherical harmonics $y_l^m(\alpha,\delta)$ in equatorial coordinates, normalised
  to RMS 1; numerical test values are in Table A.1 (App. A, p. 19).
- **Fit.** One weighted least-squares solution of 3 071 394 observation equations from quasars
  (true parallax 0), binaries (parallax difference) and clusters (unknown common parallax),
  with dataset-dependent error inflation and 5ησ outlier rejection (Sect. 2.2–3.3, p. 3–7).
- **Datasets.** QSO 1 888 148; BIN 413 023 pairs with separation above 4 arcsec; GC 689 199 stars in
  151 clusters; OC 84 596 stars in 1657 clusters (Table 1, p. 6).
- **Model selection.** AIC prefers `CY63` (520 parameters), BIC prefers `CY11` (64). `CY31` is the best
  compromise and has the smallest LMC and SMC colour–magnitude consistency scatter, 1.542 and
  1.611 µas (Table 4, p. 11; Sect. 5.2, p. 12).

## Results and validation

- The correction ranges from $-19$ to $-76$ µas for sources brighter than 20 mag, with strong
  magnitude dependence; position and colour variations at fixed magnitude are each about 5 µas RMS
  (Sect. 8, p. 17).
- The quasar median parallax is about $-32$ µas in DR2, $-29$ µas in DR3 and $-55$ µas in DR4 for
  about 30 000 quasars brighter than G = 18 (Sect. 1, p. 1–2). The DR3-to-DR4 shift of $-25$ to
  $-30$ µas is at least partly due to omitting the basic-angle coefficient $\delta C_{1,0}$ (Sect. 6.1, p. 14).
- Formal coefficient errors are about 0.5 µas, but 1–7 µas at 21 mag. The formal error of $Z$ is
  typically below 2–3 µas and rises sharply beyond G* = 20 (Sect. 6.1, p. 14).
- Stability: eight variations of the fit change $Z$ by 1.2 to 4.3 µas RMS. The largest changes come
  from adding close pairs (4.3 µas) and dropping the binaries (3.9 µas). The provisional 2023
  model `HX30` differs by 3.8 µas RMS (Sect. 6.2, p. 14–15; App. F, p. 32).
- **Residual systematics.** Quasars with G* ≤ 20 smoothed with a 5° beam show a mean corrected
  parallax of $-0.3$ µas and a standard deviation of 3.5 µas, which is about 2.3 µas after removing
  noise. Uncorrected, the mean is $-46$ µas and the RMS 7.7 µas (Sect. 6.3, p. 15–16; Fig. 12). The
  variations are weaker at $|\beta|\gtrsim45^\circ$ (Sect. 6.3, p. 16).
- **Small scales.** In the LMC and SMC, at 18 ≤ G* ≤ 20 and 0.1° smoothing, the residual standard
  deviation is 2.9 and 2.7 µas (Sect. 6.3, p. 16; Fig. 13). Small-scale variations (≲ 10°, with a
  roughly 1° "waffle") are not corrected, and can exceed 10 µas for faint sources (abstract, p. 1).
- **Local Group check (Table 6, p. 17).** Mean corrected parallax $\langle\varpi-Z\rangle$ against
  the literature value, in µas:

| Galaxy | Mean corrected | Literature | Difference | $\sigma_{{\rm tot},N}$ |
| --- | --- | --- | --- | --- |
| LMC | +21.9 | 20.2 | +1.7 | 1.0 |
| SMC | +19.6 | 16.0 | +3.6 | 1.0 |
| Sculptor | +14.8 | 11.9 | +2.9 | 5.1 |
| Fornax | +15.3 | 7.2 | +8.1 | 2.1 |
| M31 | +11.0 | 1.3 | +9.7 | 4.9 |
| M33 | −0.3 | 1.2 | −1.5 | 5.5 |

  The differences exceed $3\sigma_{{\rm tot},N}$ for the SMC and Fornax and are biased towards
  positive values, which the authors link to the +0.8 µas shift described below (Sect. 6.3, p. 17).

## Caveats and usage advice

- **How to apply.** Subtract the column from the parallax: the corrected parallax is
  `parallax - tentative_parallax_bias` (mas) (Sect. 1, p. 2; Sect. 8, p. 18). Our illustrative query,
  not from the paper:

```sql
SELECT source_id, parallax, tentative_parallax_bias,
       parallax - tentative_parallax_bias AS parallax_corrected
FROM gaiadr4.gaia_source
WHERE parallax IS NOT NULL
```

- **Validity.** The paper gives no explicit limit in ecliptic latitude. $Z$ is constant for
  G* ≤ 11 and G* ≥ 21, the colour is clamped to 1.08–1.90 µm⁻¹, and there are scant data for G ≲ 8
  and none beyond 21 mag (Sect. 4.1, p. 7; Eq. 5, p. 3).
- **Single sources.** The formal uncertainty of $Z$ (about 1.1–1.6 µas up to 20 mag) and the
  systematic term are "generally negligible, except possibly for the brightest sources", so the random
  error is usually enough (Sect. 6.3, p. 17; Table 5, p. 16).
- **Samples.** The random error falls as $N^{-1/2}$ but the systematic error falls only with the
  angular size of the sample. Use $V=V_{\rm ran}+V_{\rm sys}$, with $V_{\rm ran}$ diagonal and
  holding $\eta^2\sigma_\varpi^2$, and (Eq. 26, p. 17):

```{math}
\sigma^2_{{\rm tot},N}=w'Vw=\sigma^2_{{\rm ran},N}+\sigma^2_{{\rm sys},N}
```

  The default inflation factor is $\eta\simeq1.07$ "as indicated by the quasars" (Sect. 6.3, p. 17).
  The published $\sigma_\varpi$ are typically underestimated by at least 5% (Sect. 3.3, p. 6).
  $V^{\rm sys}$ comes from Eq. E.14 (App. E, p. 31): $V^{\rm sys}_{ij}=S_A(i)S_A(j)A(\theta_{ij})+S_B(i)S_B(j)B(\theta_{ij})$ with

```{math}
A(\theta)=0.12P_4+0.18P_5+0.70P_9\,e^{-\theta/20^\circ},\qquad B(\theta)=J_0(6.37\,\theta)\,e^{-\theta/10^\circ}
```

  where $\theta$ is in degrees in $B$, $S_A^2=D_AV_A$ and $S_B^2=D_BV_B$. The scalings are
  $V_A=\sqrt{11.0^2+10^{1.4(G^*-17.96)}}$ and $V_B=\sqrt{3.0^2+10^{1.4(G^*-17.9)}}$ in µas²,
  with $D_A=1.4$ and $D_B=2.5$ for $|\beta|<45^\circ$, and $D_A=0.1$ and $D_B=1$ otherwise
  (Eqs. E.4–E.9, p. 29–31).
- **Per-source error budget (Table 5, p. 16), in µas.** Mean bias $-60$ (G ≤ 14), $-56$ (16), $-48$ (18), $-40$ (19),
  $-32$ (20). Random error 9, 32, 95, 180, 400. Systematic error 2.0–4.8 up to 17 mag, 2.1–4.9 at 18,
  2.8–5.8 at 19, 5.7–10.7 at 20, with the lower value for $|\beta|\gtrsim45^\circ$.
- **Known deficiencies.** (a) Proximity bias of up to 15 µas in pairs closer than about 5 arcsec
  (App. B.6, p. 23). (b) Spherical-harmonic signatures at $l=4$ and 5 in the quasar covariance
  (Sect. 8, p. 17–18). (c) A global shift of about +0.8 µas: requiring `astrometric_gof_al` < 3 raises
  $Z$ by that amount (Sect. 6.2–6.3, p. 15–16). (d) A downward trend for blue faint sources
  ($\tilde\nu_{\rm eff}\gtrsim1.7$ µm⁻¹, G* > 18) seen in the LMC and SMC and not modelled (Sect. 4.2, p. 8–9).
  (e) Bright-end behaviour below G* = 8 is not modelled (Sect. 4.1, p. 7).
- **Alternatives.** The authors advise considering alternative approaches, for instance fitting the
  bias inside the astrophysical calibration of absolute magnitudes (Sect. 8, p. 17).
- **Official known issue.** The Gaia known-issues page states that subsets of Gaia-CRF4 or other
  quasars and galaxies selected by structure-sensitive statistics (`astrometric_gof_al`, the
  (BP+RP)/G flux ratio, `sea_env_flag`, `host_galaxy_detected`) show corrected parallaxes
  significantly negative, typically by 100 µas or more
  (<https://www.cosmos.esa.int/web/gaia/dr4-known-issues>). This is not in the paper.

## Extragalactic relevance

- Quasars give the only direct, model-independent estimate of the bias, assuming true parallax 0
  (Sect. 3.2, p. 5). The QSO sample is an early version of Gaia-CRF4 (the final list has 2 827 696
  sources) built from about 40 external catalogues (Sect. 3.2, p. 5). 158 630 of them (8%) have
  `unreliable_astrometry = true` and are kept (Sect. 3.2, p. 6).
- The quasar bias depends on magnitude: the mean relation has a shallow minimum near G* of 13–14, a plateau
  at G* ≲ 11 and a possible maximum near 20 (Sect. 4.1, p. 7). The paper does not quote a separate
  quasar colour slope; the datasets agree on the colour dependence for G* < 16 (Sect. 4.2, p. 7).
- The quasar position dependence is significant up to $l=6$ by AIC and $l=3$ by BIC. Coefficients from
  the brighter half (G* < 18.87, 150 893 sources) are about 0.65 times those of the fainter half
  (Sect. 4.3, p. 9–10).
- Quasars with `astrometric_gof_al` > 3 (78 233) have $\langle\varpi-Z\rangle=-14.0\pm0.8$ µas, against
  $+0.6\pm0.2$ µas for the rest. The effect is quasar-specific, stronger when faint, unexplained, and 52%
  of those sources are classified as galaxies against 1% in the rest (Sect. 6.3, p. 16).
- The LMC, SMC, Sculptor, Fornax, M31 and M33 samples validate the recipe (Table 6 above;
  App. C, p. 24–27). The LMC sample has 13.7 million members and the SMC 2.47 million (App. C, p. 25–27).
- Our inference: quasars are mostly faint (mean G* 20.1 for the faint half), so the bright end and the
  bright-end colour term rest mainly on binaries and clusters.

## Where to look in the paper

- Fig. 10 (p. 13): coefficients of `CY31` against magnitude.
- Fig. 4 and 5 (p. 8–9): mean relations against magnitude and colour.
- Fig. 8 (p. 12): LMC and SMC colour–magnitude consistency.
- Fig. 12 and 13 (p. 15–16): residual quasar and Magellanic Cloud maps.
- Table 4 (p. 11): the 36 models compared; Table 5 (p. 16): error budget; Table 6 (p. 17): Local Group.
- Appendix A (p. 19): spherical harmonics. Appendix B (p. 19–24): binary sample and proximity bias.
  Appendices C and D (p. 24–28): Local Group and cluster samples. Appendix E (p. 28–31): angular covariance.
  Appendix F (p. 32): provisional `HX30`.

## Errata and open questions

- Eq. 21 (p. 6) prints `astro_pipline` and `astrometric_params` in the PDF; the DR4 data model has
  `astro_pipeline` and `astrometric_params` (checked against `records/dr4_datamodel_columns.csv`), so only the
  first is a typo. DR4 has no `astrometric_params_solved` column; the value 95 marks a six-parameter solution.
- The paper does not say whether a bias uncertainty column exists in the main archive tables.
- G* differs from `phot_g_mean_mag` by 0.00356 mag on average (Data availability, p. 18–19).
- The sign convention in Eq. A.1 and the powers in Eq. A.2 were garbled in text extraction; use Table A.1
  to test an implementation.
