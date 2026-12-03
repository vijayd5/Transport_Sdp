from pyspark import pipelines as dp
import pyspark.sql.functions as F

@dp.view(
    name="trips_silver_staging_vw", comment="Transformed trips data ready for GDC"
)
@dp.expect("valid_date","year(trip_date) >= 2025")
@dp.expect("valid_driver_rating","driver_rating BETWEEN 1 AND 6")
@dp.expect("valid_passenger_rating","passenger_rating BETWEEN 1 AND 6")


def trips_silver():
    df_trips_bronze = spark.readStream.table("transportation.bronze.trips_bronze")
    # getting 4,5,6, chars from tripid
    df_trips_silver  = df_trips_bronze.withColumn("driver_id", F.substring(F.col("trip_id"), 4, 3))\
        .withColumnRenamed("ingestion_date_time", "bronze_ingestion_timestamp") \
        .withColumn("silver_ingestion_timestamp", F.current_timestamp())
        
    return df_trips_silver

dp.create_streaming_table(
    name="transportation.silver.trips_silver",
    comment="cleaned and validated trips with CDC upsert feature",
    table_properties={
        "quality": "silver",
        "layer" : "silver",
        "delta.enableChangeDataFeed": "true",
        "delta.autoOptimize.optimizeWrite": "true",
        "delta.autoOptimize.autoCompact": "true",
    },
)

dp.create_auto_cdc_flow(
    target="transportation.silver.trips_silver",
    source="trips_silver_staging_vw",
    keys=["trip_id"],
    sequence_by=F.col("silver_ingestion_timestamp"),
    stored_as_scd_type=1,
    except_column_list=[],
)

