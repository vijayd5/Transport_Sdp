-- =====================================================================
-- City manager access grants for transportation gold views
-- PREREQ: create these workspace groups first
--   (Admin Settings > Workspaces > Groups, or ask your admin):
--   delhi_managers, mumbai_managers, bengaluru_managers, chennai_managers,
--   hyderabad_managers, kolkata_managers, pune_managers, jaipur_managers,
--   ahmedabad_managers, kochi_managers
-- Unity Catalog has no CREATE GROUP statement in SQL - groups are created
-- in the admin UI. Then run this file from the SQL editor as a user who
-- owns the views (vijaykumar.oracle@gmail.com).
-- Each group gets USE CATALOG + USE SCHEMA + SELECT on ITS OWN city view
-- only - no access to other cities, the master view, or bronze/silver.
-- =====================================================================

-- Delhi (DL02)
GRANT USE CATALOG ON CATALOG transportation TO `delhi_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `delhi_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_delhi_vw TO `delhi_managers`;

-- Mumbai (MH01)
GRANT USE CATALOG ON CATALOG transportation TO `mumbai_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `mumbai_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_mumbai_vw TO `mumbai_managers`;

-- Bengaluru (KA03)
GRANT USE CATALOG ON CATALOG transportation TO `bengaluru_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `bengaluru_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_bengaluru_vw TO `bengaluru_managers`;

-- Chennai (TN04)
GRANT USE CATALOG ON CATALOG transportation TO `chennai_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `chennai_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_chennai_vw TO `chennai_managers`;

-- Hyderabad (TS05)
GRANT USE CATALOG ON CATALOG transportation TO `hyderabad_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `hyderabad_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_hyderabad_vw TO `hyderabad_managers`;

-- Kolkata (WB06)
GRANT USE CATALOG ON CATALOG transportation TO `kolkata_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `kolkata_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_kolkata_vw TO `kolkata_managers`;

-- Pune (MH07)
GRANT USE CATALOG ON CATALOG transportation TO `pune_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `pune_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_pune_vw TO `pune_managers`;

-- Jaipur (RJ09)
GRANT USE CATALOG ON CATALOG transportation TO `jaipur_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `jaipur_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_jaipur_vw TO `jaipur_managers`;

-- Ahmedabad (GJ08)
GRANT USE CATALOG ON CATALOG transportation TO `ahmedabad_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `ahmedabad_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_ahmedabad_vw TO `ahmedabad_managers`;

-- Kochi (KL10)
GRANT USE CATALOG ON CATALOG transportation TO `kochi_managers`;
GRANT USE SCHEMA ON SCHEMA transportation.gold TO `kochi_managers`;
GRANT SELECT ON VIEW transportation.gold.trips_kochi_vw TO `kochi_managers`;

-- =====================================================================
-- Verification (run after the grants)
-- =====================================================================
-- SHOW GRANTS ON VIEW transportation.gold.trips_delhi_vw;
-- Each view should show SELECT for exactly one <city>_managers group.
-- Add manager users to their group (admin UI) - membership is all they
-- need to query their city view.