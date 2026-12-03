

from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp,col, input_file_name
from pyspark.sql.functions import concat_ws, sha2
SOURCE_PATH = "transportation.bronze.drivers"

@dp.materialized_view(
    name="transportation.silver.drivers",
    comment="silver drivers processing using pipeline",
    table_properties={
        "quality":"silver",
        "layer":"silver",
        "delta.enableChangeDataFeed":"true", 
        "delta.autoOptimize":"true",
        "delta.autooptimize.autoCompact":"true"
    }
)
def drivers_silver():
    df_bronze = spark.read.table(SOURCE_PATH)
    #driver_code	name	phone_number	city_primary
    df_silver = df_bronze.select (col("driver_code"),col("name"),col("phone_number"),col("city_primary"), col("file_name"),   col("ingest_datetime").alias("bronze_ingest_datetime"))
    df_silver = df_silver.withColumn("silver_ingest_datetime", current_timestamp())

    return df_silver

