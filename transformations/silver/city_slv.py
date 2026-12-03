from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp,col, input_file_name
from pyspark.sql.functions import concat_ws, sha2
SOURCE_PATH = "transportation.bronze.city"

@dp.materialized_view(
    name="transportation.silver.city",
    comment="city silver processing using pipeline",
    table_properties={
        "quality":"silver",
        "layer":"silver",
        "delta.enableChangeDataFeed":"true", 
        "delta.autoOptimize":"true",
        "delta.autooptimize.autoCompact":"true"
    }
)
def city_silver():
    df_bronze = spark.read.table (SOURCE_PATH)
    #city_code	city_name	city_short_abbr
    df_silver = df_bronze.select("city_code","city_name","city_short_abbr",
    col("ingest_datetime").alias("bronze_ingest_datetime"), col("file_name"))
    df_silver = df_silver.withColumn("silver_ingest_datetime", current_timestamp())
    return df_silver

