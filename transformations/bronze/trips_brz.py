from pyspark import pipelines as dp
import pyspark.sql.functions as F
SOURCE_PATH = "/Volumes/transportation/bronze/raw_files/trips/"

@dp.table(
    name= "transportation.bronze.trips_bronze",
    comment = "Streaming trip raw files with Auto Loader",
    table_properties={
        "quality":"bronze",
        "layer":"bronze",
        "source_format":"csv",
        "delta.enableChangeDataFeed": "true",
        "delta.autoOptimize.optimizeWrite": "true",
        "delta.autoOptimize.autoCompact": "true"
    }
)
def trips_bronze():
    df =(  
         spark.readStream.format("cloudFiles") \
        .option("cloudFiles.format", "csv") \
        .option("cloudFiles.inferColumnTypes", "true") \
        .option("cloudFiles.schemaEvolutionMode", "rescue") \
        .option("cloudFiles.maxFilesPerTrigger", 10).load(SOURCE_PATH)
        )
    df = df.withColumnRenamed("distance_travelled_km","trip_distance_km")
    df = df.withColumn("filename",F.col("_metadata.file_path"))
    df = df.withColumn("ingest_datetime",F.current_timestamp())
    return df
  