
from pyspark import pipelines as dp
from pyspark.sql.functions import current_timestamp,col, input_file_name
from pyspark.sql.functions import concat_ws, sha2
SOURCE_PATH = "/Volumes/transportation/bronze/raw_files/fares_master.csv"

@dp.materialized_view(
    name="transportation.bronze.fares",
    comment="trip fare master raw file processing using pipeline",
    table_properties={
        "quality":"bronze",
        "layer":"bronze",
        "source_format":"csv",
        "delta.enableChangeDataFeed":"true", 
        "delta.autoOptimize":"true",
        "delta.autooptimize.autoCompact":"true"
    }
)
def fares_bronze():
    df = spark.read.format("csv").option("header",'true').option("inferSchema",'true').option("mode","PERMISSIVE").option("mergeSchema", "true").option("columnNameofCorruptRecord","_corrupt_record").load(SOURCE_PATH)

    df = df.withColumn("ingest_datetime", current_timestamp())
    df = df.withColumn("file_name", col("_metadata.file_path"))

    return df

