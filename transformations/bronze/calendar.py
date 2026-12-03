from pyspark.sql.functions import explode, expr, dayofmonth, month, weekofyear, year
from pyspark import pipelines as dp

#start_date = spark.conf.get("start_date", "01-05-2026")
#end_date = spark.conf.get("end_date", "31-10-2026")
start_date = spark.conf.get("start_date")
end_date = spark.conf.get("end_date")

#print(f'{start_date}')
#print(f'{end_date}')

@dp.materialized_view(
    name="transportation.silver.dim_calendar",
    comment="Exploded calendar dimension table generated dynamically using config variables",
    table_properties={
        "quality": "silver",
        "layer": "silver",
        "delta.autoOptimize": "true"
    }
)
def cal_generator():
    df = spark.range(1).select(
        explode(
            expr(f"sequence(to_date('{start_date}', 'dd-MM-yyyy'), to_date('{end_date}', 'dd-MM-yyyy'), interval 1 day)")
        ).alias("cal_date")
    )
    df = df.withColumn("day", dayofmonth("cal_date"))
    df = df.withColumn("month", month("cal_date"))
    df = df.withColumn("year", year("cal_date"))
    df = df.withColumn("day_name", expr("date_format(cal_date, 'E')"))

    df = df.withColumn("week", expr("ceil(dayofmonth(cal_date) / 7)"))
    df = df.withColumn("month_name", expr("date_format(cal_date, 'MMMM')"))
    df = df.withColumn("quarter", expr("date_format(cal_date, 'Q')"))
    df = df.withColumn("day_of_year", expr("date_format(cal_date, 'D')"))

    df = df.withColumn("week_of_year", weekofyear("cal_date"))
    return df