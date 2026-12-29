"""Build ag_data.duckdb, one database with every table here. Run: python load.py"""
from pathlib import Path
import duckdb

HERE = Path(__file__).resolve().parent

def main():
    db = HERE / "ag_data.duckdb"
    if db.exists(): db.unlink()
    c = duckdb.connect(str(db))
    for n in sorted({f.name.split(".")[0] for f in (HERE / "tables").glob("*.parquet")}):
        c.execute(f"create table {n} as select * from read_parquet(?)", [str(HERE / f"tables/{n}.*parquet")])
        print(n, c.execute(f"select count(*) from {n}").fetchone()[0])
    c.execute("create table county_year as select * from read_parquet(?)", [str(HERE / "county/county_year_*.parquet")])
    c.execute("create table county_measures as select * from read_csv(?)", [str(HERE / "county/measures.csv")])
    c.execute("create table counties as select * from read_csv(?, types={'fips':'VARCHAR'})", [str(HERE / "county/counties.csv")])
    print("wrote", db)

if __name__ == "__main__": main()
