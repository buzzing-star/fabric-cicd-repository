-- Fabric notebook source

-- METADATA ********************

-- META {
-- META   "kernel_info": {
-- META     "name": "synapse_pyspark"
-- META   },
-- META   "dependencies": {
-- META     "lakehouse": {
-- META       "default_lakehouse": "89134629-fa61-45fa-a032-84904d2bb1f7",
-- META       "default_lakehouse_name": "retail_lakehouse",
-- META       "default_lakehouse_workspace_id": "9c2e3b3a-c09b-4dc5-a1f3-44d298a3ff7a",
-- META       "known_lakehouses": [
-- META         {
-- META           "id": "89134629-fa61-45fa-a032-84904d2bb1f7"
-- META         }
-- META       ]
-- META     }
-- META   }
-- META }

-- CELL ********************

SELECT *
FROM dbo.sales
ORDER BY sale_amount ASC;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }
