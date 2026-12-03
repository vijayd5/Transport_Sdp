create or replace view transportation.gold.trips_gold_master_vw as
(SELECT
    t.trip_id,
    t.trip_date,
    t.city_id,
    c.city_name,
    t.driver_id,
    d.name AS driver_name,
    d.phone_number AS driver_phone,
    t.passenger_type,
    t.trip_distance_km,
    t.fare_amount,
    t.driver_rating,
    t.passenger_rating, cal.*
FROM transportation.silver.trips_silver t
JOIN transportation.silver.city    c ON t.city_id     = c.city_code
JOIN transportation.silver.drivers d ON t.driver_id   = d.driver_code
JOIN transportation.silver.dim_calendar cal on cal.cal_date = t.trip_date
)