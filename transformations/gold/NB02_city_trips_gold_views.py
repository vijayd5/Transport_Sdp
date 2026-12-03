# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT
# MAGIC   u.identity_metadata.run_as AS user,
# MAGIC   u.usage_metadata.genie.surface AS genie_surface,
# MAGIC   SUM(CASE WHEN u.sku_name = 'GENIE_FREE_USAGE' THEN u.usage_quantity ELSE 0 END) AS free_dbus,
# MAGIC   SUM(CASE WHEN u.sku_name != 'GENIE_FREE_USAGE' THEN u.usage_quantity ELSE 0 END) AS paid_dbus
# MAGIC FROM system.billing.usage u
# MAGIC WHERE u.billing_origin_product = 'GENIE'
# MAGIC   AND u.usage_date >= DATE_TRUNC('MONTH', CURRENT_DATE)
# MAGIC GROUP BY
# MAGIC   u.identity_metadata.run_as,
# MAGIC   u.usage_metadata.genie.surface
# MAGIC ORDER BY user, genie_surface
# MAGIC