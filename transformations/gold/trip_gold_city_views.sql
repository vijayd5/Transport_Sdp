create or replace view transportation.gold.trips_delhi_vw
COMMENT 'Trips for Delhi (city_id=DL02) - grant to Delhi city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'DL02';

create or replace view transportation.gold.trips_mumbai_vw
COMMENT 'Trips for Mumbai (city_id=MH01) - grant to Mumbai city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'MH01';

create or replace view transportation.gold.trips_bengaluru_vw
COMMENT 'Trips for Bengaluru (city_id=KA03) - grant to Bengaluru city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'KA03';

create or replace view transportation.gold.trips_chennai_vw
COMMENT 'Trips for Chennai (city_id=TN04) - grant to Chennai city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'TN04';

create or replace view transportation.gold.trips_hyderabad_vw
COMMENT 'Trips for Hyderabad (city_id=TS05) - grant to Hyderabad city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'TS05';

create or replace view transportation.gold.trips_kolkata_vw
COMMENT 'Trips for Kolkata (city_id=WB06) - grant to Kolkata city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'WB06';

create or replace view transportation.gold.trips_pune_vw
COMMENT 'Trips for Pune (city_id=MH07) - grant to Pune city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'MH07';

create or replace view transportation.gold.trips_jaipur_vw
COMMENT 'Trips for Jaipur (city_id=RJ09) - grant to Jaipur city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'RJ09';

create or replace view transportation.gold.trips_ahmedabad_vw
COMMENT 'Trips for Ahmedabad (city_id=GJ08) - grant to Ahmedabad city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'GJ08';

create or replace view transportation.gold.trips_kochi_vw
COMMENT 'Trips for Kochi (city_id=KL10) - grant to Kochi city manager'
AS
SELECT * FROM transportation.gold.trips_gold_master_vw
WHERE city_id = 'KL10';