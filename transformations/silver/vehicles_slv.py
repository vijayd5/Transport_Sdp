

from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp,col, input_file_name
from pyspark.sql.functions import concat_ws, sha2
SOURCE_PATH = "transportation.bronze.vehicles"

@dp.materialized_view(
    name="transportation.silver.vehicles",
    comment="vehicle silver processing using pipeline",
    table_properties={
        "quality":"silver",
        "layer":"silver",
        "delta.enableChangeDataFeed":"true", 
        "delta.autoOptimize":"true",
        "delta.autooptimize.autoCompact":"true"
    }
)
def vehicles_silver():
    df_bronze = spark.read.table("transportation.bronze.vehicles")
    df_silver = df_bronze.select(
        col("vehicle_id").alias("id"),
        col("make"),col("type"),col("capacity"),col("year_of_make"),col("owner_name"),col("owner_phone"),col("attached_date"),col("last_service_date"),col("car_number_plate"),col("registration_certificate_number"),col("outstation_trips_allowed"),col("driver_code"),col("ingest_datetime").alias("bronze_ingest_datetime"),col("file_name")
        )
    df_silver = df_silver.withColumn("silver_ingest_datetime", current_timestamp())
    return df_silver

