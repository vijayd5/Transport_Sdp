# transportation-bronze — SDP Medallion Pipeline

Databricks Spark Declarative Pipeline (SDP, serverless + Photon): bronze → silver → gold
for the transportation domain in catalog `transportation`.

## Layout
- `transformations/bronze/` — Auto Loader streaming table (trips) + batch MVs (city, drivers, fares, vehicles) + calendar generator
- `transformations/silver/` — silver MVs + trips_silver streaming table (CDC upsert)
- `transformations/gold/` — gold master view + 10 city views (+ notebook)
- `sql/` — grants for city managers
- `maintenance/` — orphan table cleanup script
- `pipelines/` — pipeline settings export (54ebe209) for re-creation
- `seed_data/` — 4 dimension CSVs (trips files shared with Meta_AutoLoader — not duplicated)
- `TRANSPORT_SDP_objects_lookup.csv` — full inventory of DB objects, pipeline files, SQL, seeds

## Re-create
1. Create catalog/schemas (`transportation.bronze/silver/gold`) and volume `transportation.bronze.raw_files`
2. Upload `seed_data/` CSVs + trips files to the volume
3. Create the pipeline from `pipelines/transportation-bronze.json` (update the library glob path)
4. Run; then apply `sql/grants_city_managers.sql`

## Note
`raw_files/trips/` is a shared source folder — also ingested by the separate Meta_AutoLoader project.
