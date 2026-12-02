# Release overview

What is Gaia DR4, what does it contain, and what changed since DR3? This page gives the
essential facts of the release and the changes that matter when moving an analysis from DR3 to
DR4. It is the first page to read before using the data.

## In short

- Gaia DR4 was released on 2 December 2026. It is based on 66 months of observations,
  25 July 2014 10:30 UTC to 20 January 2020 22:00 UTC, against 34 months for DR3
  ([DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4)).
- The reference epoch is J2017.5 (DR3: J2016.0); positions are in ICRS, aligned with Gaia-CRF4,
  and times in TCB ([data model, `gaia_source`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html)).
- About 2.8 billion sources have astrometry and photometry in the `all_source_*` tables; the
  consolidated `gaia_source` has 2,000,033,276 ([DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4)).
- Every astrometric solution has six parameters (position, parallax, proper motion,
  pseudocolour) or two (position only); there are no five-parameter solutions
  ([Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.1, p. 27).
- Epoch data are published for all sources for the first time: astrometry, images, photometry,
  BP/RP and RVS spectra, radial velocities. The release totals about 400 TB, against 10 TB for
  DR3 ([data products](data_products.md)).
- Most objects keep their DR3 `source_id`, but merges, splits and deletions changed others: match
  through `dr3_neighbourhood` ([data access](data_access.md)).

## Key numbers

| Quantity | DR4 value | Source |
| --- | --- | --- |
| Observation period | 25 July 2014 – 20 January 2020 (66 months) | [DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4) |
| Astrometric baseline | 1927.8 d (5.28 yr), from 11 October 2014; DR3 2.76 yr | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 2.2, p. 3 |
| Sources in `all_source_astrometry` | 2,793,009,568 | [DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4) |
| Sources in `gaia_source` | 2,000,033,276 | same |
| High-confidence core solutions | 1,835,244,762 six-parameter and 147,185,303 two-parameter | [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md), Sect. 7.1, p. 27 |
| Median parallax uncertainty | 0.0084 mas at $G$ = 9–12; 0.0188 mas at 15; 0.089 mas at 18; 0.372 mas at 20; 1.956 mas at 21 | same, Table 10, p. 28 |
| Global parallax zero point | $-46$ µas (median for Gaia-CRF4 quasars); DR3 $-20$ µas | same, Sect. 7.5, p. 31 |
| Valid radial velocities | 84,672,577 of 250,019,611 produced | [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md), Sect. 4.5, p. 6 |
| Mean BP/RP spectra | 1,824,229,813 sources | [DR4 overview](https://www.cosmos.esa.int/web/gaia/dr4) |
| Variability summary | 403,061,676 sources | same |
| Non-single-star orbits | 5,901,111 in `nss_two_body_orbit` | same |
| Galaxy and quasar candidates | 8,120,093 and 5,370,820 | same |

Precision depends strongly on magnitude; the full tables are on the
[astrometry](../core/astrometry.md) page.

## What changed since DR3

| Topic | Change | More |
| --- | --- | --- |
| Catalogue structure | `gaia_source` is consolidated from several pipelines; `all_source_*` tables hold nearly all sources; `*_origin` columns name the source of each value | [Data products](data_products.md) |
| Identifiers | Some DR3 identifiers were merged, split or deleted; `dr3_neighbourhood` links DR3 and DR4 | [Data access](data_access.md) |
| Astrometry | Six-parameter solutions for all; acceptance relaxed ($N_{vpu}\ge8$, $\sigma_{5d,max}<50$ mas) with a new `unreliable_astrometry` flag; `ruwe` and `astrometric_excess_noise` rescaled; `astrometric_excess_noise_sig` removed; `astrometric_gof_al` recommended | [Astrometry](../core/astrometry.md) |
| Parallax bias | A tentative correction, `tentative_parallax_bias`, in `gaia_source` and `all_source_astrometry`; the zero point is more negative but more uniform | [Parallax zero point](../core/parallax_zero_point.md) |
| Photometry | No `phot_bp_rp_excess_factor`; G photometry provenance and reliability flags; archive magnitudes need +0.0036 (G) and +0.0060 (BP) mag to reach the official v3.5 system | [Photometry](../core/photometry.md) |
| Source environment | SEAPipe resolves companions and flags extended sources (`sea_env_flag`) | [Extended and compact sources](../extragalactic/extended_sources.md) |
| Crowded fields | A dedicated image analysis in nine dense regions | [Crowded fields](../core/crowded_fields.md) |
| Extragalactic | Larger candidate tables, bulge-plus-disc fits, Gaia-CRF4, a lens search, a second variable-AGN catalogue | [Extragalactic](../extragalactic/index.md) |
| Classification | DSC has six classifiers and three classes (star, galaxy, quasar) | [Astrophysical parameters](../core/astrophysical_parameters.md) |
| Epoch data | Astrometry, images, photometry, BP/RP and RVS spectra and RVs per transit | [Data access](data_access.md) |

## Credit and citation

The Gaia data are free to use "provided credit is given to 'ESA/Gaia/DPAC'". Papers using DR4
should carry the acknowledgement text given in the documentation and cite the Gaia mission paper
(Gaia Collaboration 2016), the DR4 summary paper ("Gaia Data Release 4: content and
properties"), and the papers describing the data used, such as the catalogue validation paper
(Fabricius 2026)
([credit and citation instructions](https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/)).

The acknowledgement, copied from that page:

```text
This work has made use of data from the European Space Agency (ESA) mission Gaia
(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis
Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC
has been provided by national institutions, in particular the institutions participating in
the Gaia Multilateral Agreement.
```

## Sources

- DR4 overview and content: <https://www.cosmos.esa.int/web/gaia/dr4> (read 2026-12-02).
- DR4 data model: <https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/>.
- Credit and citation instructions:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/>.
- [Hernández et al. 2026](../references/papers/hernandez2026_astrometric_solution.md);
  [Sartoretti et al. 2026](../references/papers/sartoretti2026_rvs_products.md).
