# Data access

How do I get Gaia DR4 data: catalogue rows, epoch data and spectra, or the whole release? This
page describes the services of the ESA Gaia Archive as they stand on release day, with their
limits, and how to match DR4 sources to DR3. It is for anyone about to write a first query.

## In short

- Tables (96 of the 117 main tables) are served by TAP and queried in ADQL; epoch data, spectra,
  images and MCMC samples (21 products) are served by DataLink and retrieved per source
  ([DR4 content page](https://www.cosmos.esa.int/web/gaia/dr4); counts from
  `records/dr4_archive_tables.csv`).
- Anonymous users get 50,000 rows per query, a 1-minute limit on synchronous and asynchronous
  queries, and 50 sources per DataLink request. A free account raises the asynchronous limit to
  120 minutes, removes the row limit and allows 5000 sources per DataLink request
  ([user quotas](https://www.cosmos.esa.int/web/gaia-users/archive/collaborate#GaiaArchiveUserQuotas)).
- The whole release is available as VOParquet files in 1,788 HEALPix "regions"
  ([archive release notes](https://www.cosmos.esa.int/web/gaia-users/archive/release-notes),
  version 4.0, 2026-12-02).
- Do not assume that a DR3 `source_id` names the same object in DR4; use `dr3_neighbourhood`.

## Archive services

| Service | Address | Use |
| --- | --- | --- |
| Archive web interface | <https://gea.esac.esa.int/archive/> | Basic form, ADQL tab, single-object tool |
| TAP | `https://gea.esac.esa.int/tap-server/tap` (`/sync` and `/async`) | ADQL queries on the catalogue tables |
| DataLink discovery | `https://gea.esac.esa.int/data-server/datalink/links` | List the products available for a source |
| DataLink retrieval | `https://gea.esac.esa.int/data-server/data` | Download epoch data, spectra, images |
| Bulk download | "Download" button on the archive landing page | VOParquet files of whole tables |
| Python | `astroquery.gaia` | TAP and DataLink from Python |

Addresses are from the
[programmatic access help](https://www.cosmos.esa.int/web/gaia-users/archive/programmatic-access).
Archive version 4.0 also changed the following: the basic form now writes ADQL that propagates
positions to the DR4 epoch, J2017.5; VOSpace has been discontinued; and users should update
Astroquery ([release notes](https://www.cosmos.esa.int/web/gaia-users/archive/release-notes)).

## Limits

| Item | Anonymous | Authenticated |
| --- | --- | --- |
| Synchronous query time-out | 60 sec | 60 sec |
| Asynchronous query time-out | 1 min | 120 min |
| Maximum number of queued queries | 50 | 50 |
| Maximum number of active queries | 100 | 5 |
| Maximum number of rows returned per query | 50 000 | unlimited |
| Maximum number of sources per query for DataLink | 50 | 5000 |
| Query (job) retention time | 24 h | unlimited |
| Persistent jobs (ADQL query output) | N/A | 20 GB |
| User tables | N/A | 1 GB |

The table is copied from the
[user quotas](https://www.cosmos.esa.int/web/gaia-users/archive/collaborate#GaiaArchiveUserQuotas).
The page adds that the anonymous limits on active and queued queries apply "for the total pool of
anonymous users at any given time".

:::{note}
On release day our anonymous TAP queries were refused with HTTP 429 because the anonymous queue
was full ("maximum number of jobs allowed per user in the queue (50)"). The shared pool explains
this. Register an account before relying on the archive for any real work.
:::

## TAP and ADQL

Catalogue tables live in the schema `gaiadr4`, so the main table is `gaiadr4.gaia_source`. The
help page gives curl examples; this one is copied from it (it queries DR1):

```bash
curl "https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=votable&QUERY=SELECT+TOP+5+source_id,ra,dec+FROM+gaiadr1.gaia_source"
```

Asynchronous jobs are started with a POST to `/tap-server/tap/async` and return a job URL whose
`/results/result` holds the output. Authenticated access stores a session cookie from
`https://gea.esac.esa.int/tap-server/login`
([programmatic access help](https://www.cosmos.esa.int/web/gaia-users/archive/programmatic-access)).

Boolean columns in DR4 are compared with quoted strings, for example
`host_galaxy_detected = 'True'`, as in the official queries quoted on the
[galaxy and quasar candidates](../extragalactic/galaxy_quasar_candidates.md) page. The
[writing-queries help](https://www.cosmos.esa.int/web/gaia-users/archive/writing-queries) gives
the ADQL implementation and advice on slow queries.

:::{tip}
Our advice: write every ADQL query used by a page or an analysis into a file under version
control, with the date it was run and the number of rows it returned. The archive and the
known-issues list change after the release.
:::

## DataLink products

DR4 serves 21 products through DataLink
([DataLink products help](https://www.cosmos.esa.int/web/gaia-users/archive/datalink-products)):

| Group | Retrieval types |
| --- | --- |
| Astrometry | `EPOCH_ASTROMETRY`, `EPOCH_ASTROMETRY_BRIGHT`, `EPOCH_ASTROMETRY_CROWDED_FIELD` |
| Photometry | `EPOCH_PHOTOMETRY` (G, BP, RP per field-of-view transit), `EPOCH_PHOTOMETRY_CCD` (G per CCD), `EPOCH_PHOTOMETRY_CROWDED_FIELD` |
| RVS spectroscopy | `MEAN_SPECTRUM_RVS`, `EPOCH_SPECTRUM_RVS`, `EPOCH_PARAMETERS_RVS_SINGLE`, `EPOCH_PARAMETERS_RVS_DOUBLE` |
| BP/RP spectroscopy | `MEAN_SPECTRUM_XP`, `MEAN_SPECTRUM_XP_GRAVLENS`, `EPOCH_SPECTRUM_XP`, `EPOCH_SPECTRUM_XP_SSO`, `EPOCH_SPECTRUM_XP_CROWDING` |
| Images | `EPOCH_IMAGE`, `CROWDED_FIELD_IMAGE`, `RESIDUAL_IMAGE` (point source removed, selected sources with G < 13) |
| Other | `EPOCH_FLAGS_NSS`, `EPOCH_FLAGS_VARI`, `MCMC_GSP_PHOT` |

The mean BP/RP spectra in DR4 are a DataLink product (`xp_continuous_mean_spectrum`, 1,824,229,813
sources, 22 TB), not a TAP table ([data products](data_products.md)).

Request parameters, copied from the
[programmatic access help](https://www.cosmos.esa.int/web/gaia-users/archive/programmatic-access):

| Parameter | Values | Mandatory | Default |
| --- | --- | --- | --- |
| `RETRIEVAL_TYPE` | a retrieval type above, or `ALL` | Yes | — |
| `ID` | Gaia designation, source, transit or image identifier | Yes | — |
| `RELEASE` | `Gaia+DR4`, `Gaia+DR3`, `Gaia+DR2` | No | `Gaia+DR4` |
| `LINKING_PARAMETER` | `SOURCE_ID`, `TRANSIT_ID`, `IMAGE_ID` | No | `SOURCE_ID` |
| `FORMAT` | `VOTABLE`, `VOTABLE_PLAIN`, `FITS`, `CSV`, `ECSV` | No | `VOTABLE` |
| `DATA_STRUCTURE` | `DATAMODEL_STANDARD`, `DATAMODEL_GAIA` | No | `DATAMODEL_STANDARD` |

`ID` accepts a single identifier or designation, a comma-separated list, an inclusive range
(`source_id1-source_id2`), a column of an ADQL job (`job:<job_id>.source_id`) or a column of a user
table (`user_<username>.<table_name>.source_id`). Astroquery defaults to `retrieval_type` `ALL`;
the command line has no default.

Two examples from the help page. The first lists the products of a source; the second retrieves
mean BP/RP spectra for a range of sources. The help page prints the second with `ID=ID=`; we
removed the duplicated key.

```bash
curl "https://gea.esac.esa.int/data-server/datalink/links?ID=2821795907072&RELEASE=Gaia+DR4"
curl "https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=MEAN_SPECTRUM_XP&ID=2208338661667100288-2208338665959475840&FORMAT=VOTABLE_PLAIN" -o xp_mean_spectra.zip
```

## Bulk download

The bulk-download FAQ ([Gaia FAQ](https://www.cosmos.esa.int/web/gaia/faqs), "Gaia DR4 Bulk
Download: Regions, Sectors and Parquet Files") states:

- All `source_id`-based products share one partition into 1,788 HEALPix tiles ("regions") of
  levels 2 to 6, chosen so that no region holds more than about 3.5 million
  `all_source_astrometry` sources.
- Each region holds sectors of at most 10 GB, and each sector holds Parquet files of up to about
  300 MB, named `<table_name>_<region>_<sector_number>_<file_number>.parquet`.
- `source_id >> 43` gives the HEALPix level-8 tile of a source; the attached
  `healpix_distribution_dr4_hexEncoded_3500000obj.csv` maps level-8 ranges to region names.
- Files inside a region are split by size, not by position; the minimum and maximum `source_id`
  in each file's metadata locate a source. An Apache Iceberg catalogue is expected in 2027.

## Matching DR4 to DR3

`dr3_neighbourhood` (2,448,832,159 rows) lists, for each DR4 source, the E/DR3 sources within its
neighbourhood. The DR4 content page warns that users "must not simply extract the record from DR4
having the same source identifier". The data model adds that most objects keep their identifier,
but merging, splitting and deletion during the DR4 processing changed others
([`dr3_neighbourhood` data model](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_cross_match/ssec_dm_dr3_neighbourhood.html)).

| Column | Meaning |
| --- | --- |
| `source_id`, `dr3_source_id` | DR4 and E/DR3 identifiers |
| `angular_distance` | Separation in mas, with the DR4 position propagated to J2016.0 by the DR4 proper motion when available |
| `magnitude_difference` | $G_{DR4}-G_{DR3}$ in mag |
| `proper_motion_propagation` | True if the DR4 position was propagated |
| `probable_match` | True if `angular_distance` < 60 mas and $-0.25 \le G_{DR4}-G_{DR3} \le 0.35$; the data model calls the criterion "probably conservative" and the colour window asymmetric because the G passband and zero point changed |

:::{warning}
`dr3_neighbourhood` uses the DR4 proper motion to propagate positions. For the nearly 3 million
binaries whose `gaia_source` proper motion is missing, and for high proper-motion stars among them,
the match can fail; see [known issues](known_issues.md).
:::

For galaxies, the G magnitude depends on the window and the processing, so the photometric window
of `probable_match` can reject a true counterpart. Our advice: for extended sources inspect
`angular_distance` and `magnitude_difference` rather than relying on `probable_match`.

## Tutorials

The ESA Gaia notebooks repository has a DR4 folder
(<https://github.com/esa/gaia-jupyter-notebooks/tree/main/data-release-4-tutorials>) with
notebooks on the origin of `gaia_source` parameters, epoch images, epoch astrometry,
`nss_resolved_pair`, `nss_two_body_orbit`, and the mean BP/RP spectra including the GravLens
spectra ([notebooks page](https://www.cosmos.esa.int/web/gaia-users/archive/notebooks)).

## Open questions

- The anonymous queue was full on release day, so the counts on these pages that need a TAP query
  (for example `in_crf4` in `gaia_crf4`) were not run. Rerun them with an account.

## Sources

- Programmatic access: <https://www.cosmos.esa.int/web/gaia-users/archive/programmatic-access>
  (read 2026-12-02).
- DataLink products: <https://www.cosmos.esa.int/web/gaia-users/archive/datalink-products>.
- User quotas: <https://www.cosmos.esa.int/web/gaia-users/archive/collaborate#GaiaArchiveUserQuotas>.
- Archive release notes, version 4.0: <https://www.cosmos.esa.int/web/gaia-users/archive/release-notes>.
- Gaia FAQ (bulk download): <https://www.cosmos.esa.int/web/gaia/faqs>.
- `dr3_neighbourhood` data model:
  <https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_cross_match/ssec_dm_dr3_neighbourhood.html>.
- DR4 content page and table list: <https://www.cosmos.esa.int/web/gaia/dr4>;
  `records/dr4_archive_tables.csv`.
