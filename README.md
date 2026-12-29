# US farm and food data

120 tables on US farming, food, land, water, weather, prices and freight, cleaned and matched to counties. Nearly all of it comes from federal agencies.

- 107,850,282 rows and about 2.6 billion filled-in cells, in parquet files totalling 1.5 GB.
- A ready-made county table: 1,051 measures for 3,144 counties, 19.8 million figures from 1980 on.
- Pulled in December 2026. It is a snapshot, not a live feed.

## What is here

| Folder or file | What it holds |
| --- | --- |
| `county/` | One tidy table, `fips, year, measure, value`, with a dictionary in `measures.csv`. Start here |
| `tables/` | The full source tables, one parquet file each |
| [TABLES.md](TABLES.md) | What each table holds, its years, its columns and what to watch for |
| [SOURCES.md](SOURCES.md) | Where each table came from |
| `load.py` | Builds one DuckDB database from everything |

GitHub caps files at 100 MB, so `business_dynamics_county`, `federal_food_contracts`, `grain_transport`, `nass_state` come in parts. Read them together with `tables/<name>.*parquet`.

## Try it

You can query a file directly:

```python
import duckdb
duckdb.sql("""
  select c.county, c.state, y.value as cattle
  from 'county/county_year_*.parquet' y join 'county/counties.csv' c on c.fips = y.fips::int
  where y.measure = 'cattle' and y.year = 2026
  order by cattle desc limit 10
""").show()
```

Or build the whole database, then open `ag_data.duckdb` in anything that reads DuckDB:

```bash
pip install -r requirements.txt
python load.py
```

## Before you use a number

- **Missing is not zero.** USDA withholds a figure when it could reveal one farm. `suppressed` in the NASS tables and `missing_means` in `measures.csv` say how to read a gap.
- **Many tables hold totals and their parts together.** Check `unit`, `item`, `domain`, `level` or `series` before adding anything up.
- **Satellite acres are estimates.** `cropland_county` can mistake one crop for another, more so for small crops and early years.
- **Some values look wrong.** `county/flagged.csv` lists the ones our own checks caught in the county table. The source tables are as published.

## Not in here

- The tables that name or locate individuals: farm owners, well and water right owners, permit holders, organic farms, livestock permits, land parcels.
- Phone numbers, and vendor names on federal food contracts.
- Sources whose terms limit sharing or that we could not confirm, among them FAOSTAT, the Kansas City and Dallas Fed farm surveys, university crop budgets and grain basis, U.S. Wheat Associates, and lists of mills and food plants.

## License

Our cleaning and matching is [CC BY 4.0](LICENSE-DATA.md), credit "Arcadian Prairie county data". Code is [MIT](LICENSE). Federal figures are in the public domain, and the credits a few sources ask for are in [SOURCES.md](SOURCES.md). No agency listed here has reviewed or endorsed this work, and it comes with no warranty.
