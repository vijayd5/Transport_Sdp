"""
Cleanup script for the `transportation` catalog (pipeline `transportation-bronze`).

Purpose: find and optionally drop ORPHANED SDP internal backing tables
(`__materialization_mat_<pipeline_id>_<dataset>_<N>`) whose parent dataset
(table/view) no longer exists — e.g. leftovers after trips.py / fact_trips.py
were deleted and their published tables dropped.

SAFETY:
  * Detection only by default. Set EXECUTE = True to actually drop orphans.
  * Tables whose parent dataset still exists are NEVER touched.
  * Deltas tables for active MVs/STs (city, drivers, vehicles, fares,
    trips_bronze, trips_silver, dim_calendar, ...) are all reported as ACTIVE.

STATUS (verified 2026-11-17): 11 active backing tables, 0 orphans.
The old __materialization_..._trips_1 / _fact_trips_1 leftovers are already
gone — running this today drops nothing.

Run inside a Databricks notebook/SQL context where `spark` is available.
"""

# ---------------------------------------------------------------- config ---
CATALOG = "transportation"
PIPELINE_ID = "54ebe209-5678-464f-a3cf-70a327050244"  # transportation-bronze
EXECUTE = False  # <-- set True ONLY after reviewing the detected orphans

PREFIX = "__materialization_mat_" + PIPELINE_ID.replace("-", "_") + "_"

# ------------------------------------------------------------ detection ---
internal_tables = spark.sql(fR"""
    SELECT table_schema, table_name
    FROM {CATALOG}.information_schema.tables
    WHERE table_catalog = '{CATALOG}'
      AND table_name LIKE '\_\_%'      -- all internal __ tables
    ORDER BY table_schema, table_name
""").collect()

orphans, active = [], []
for row in internal_tables:
    name = row["table_name"]
    rest = name.replace(PREFIX, "", 1)
    parts = rest.rsplit("_", 1)
    dataset = parts[0] if len(parts) == 2 and parts[1].isdigit() else rest

    parent_exists = spark.sql(fR"""
        SELECT 1 FROM {CATALOG}.information_schema.tables
        WHERE table_schema = '{row["table_schema"]}'
          AND table_name = '{dataset}'
        LIMIT 1
    """).count()

    entry = {
        "schema": row["table_schema"],
        "internal_table": name,
        "parent_dataset": dataset,
        "status": "ACTIVE" if parent_exists else "ORPHANED",
    }
    (active if parent_exists else orphans).append(entry)

# --------------------------------------------------------------- report ---
print(f"Internal backing tables found : {len(internal_tables)}")
print(f"  ACTIVE  (keep, parent exists): {len(active)}")
print(f"  ORPHANED (parent is gone)   : {len(orphans)}")

for e in active:
    print(f"  [KEEP]    {e['schema']}.{e['parent_dataset']}")
for e in orphans:
    print(f"  [ORPHAN]  {e['schema']}.{e['internal_table']}  (dataset '{e['parent_dataset']}' no longer exists)")

# --------------------------------------------------- optional cleanup -----
if EXECUTE and orphans:
    print(f"\nDropping {len(orphans)} orphaned table(s)...")
    for e in orphans:
        full = f"{CATALOG}.{e['schema']}.{e['internal_table']}"
        spark.sql(f"DROP TABLE IF EXISTS {full}")
        print(f"  dropped: {full}")
else:
    print("\nNo changes made." if not orphans else "\nOrphans detected but EXECUTE=False — nothing dropped.")

# --------------------------------------------------------- verification ---
remaining = spark.sql(fR"""
    SELECT COUNT(*) AS still_present
    FROM {CATALOG}.information_schema.tables
    WHERE table_catalog = '{CATALOG}'
      AND table_name LIKE '\_\_%'
""").collect()[0]["still_present"]
print(f"\nInternal __ tables remaining in {CATALOG}: {remaining}")
