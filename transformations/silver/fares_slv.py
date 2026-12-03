
from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp,col, input_file_name
from pyspark.sql.functions import concat_ws, sha2
SOURCE_PATH = "transportation.bronze.fares"

@dp.materialized_view(
    name="transportation.silver.fares",
    comment="trip fare silver  processing using pipeline",
    table_properties={
        "quality":"silver",
        "layer":"silver",
        "delta.enableChangeDataFeed":"true", 
        "delta.autoOptimize":"true",
        "delta.autooptimize.autoCompact":"true"
    }
)
def fares_bronze():
    df_bronze = spark.read.table(SOURCE_PATH)
    df_silver = df_bronze.select(
        col("fare_id").alias("fare_id"),
        col("vehicle_type").alias("vehicle_type"),
        col("vehicle_make").alias("vehicle_make"),
        col("fare_per_km").alias("fare_per_km"),
        col("ingest_datetime").alias("bronze_ingest_datetime"),
        col("file_name")
        )
    df_silver = df_silver.withColumn("silver_ingest_datetime", current_timestamp())

    return df_silver

