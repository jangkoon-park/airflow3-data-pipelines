# Chapter 13 - NYC taxi vs Citi Bike

Pipeline: Citi Bike API + taxi file server -> MinIO (raw) -> pandas (processed parquet) -> Postgres -> web page. Runs every 15 minutes.

## Verified
- All 6 tasks of nyc_dag succeed and the result page compares average trip times.
- The load step is idempotent: re-running both to_db tasks kept the row counts (108 taxi, 54 bike) because rows of the same data interval are deleted before insert.

## Fixes
- taxi_zones.zip keeps its files in a subfolder, so geopandas could not open it. Fixed by pointing to the .shp inside the zip.
- The MinIO images could not be pulled, so pgsty/silo was used instead (mc -> mcli).
- Only December and January bike data are loaded to fit the disk (postgres-init.sh).

## Limitation (from reading the code, not run)
- The download step is not reproducible: the bike API returns the latest 15 minutes at call time, not the data interval. Requesting an explicit time range would fix this.
