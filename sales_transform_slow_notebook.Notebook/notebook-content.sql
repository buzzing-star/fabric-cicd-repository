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

-- CELL ********************

SELECT *
FROM
(
   SELECT *
   FROM dbo.sales
   ORDER BY sale_amount ASC
) s
ORDER BY sale_date DESC;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }

-- CELL ********************

SELECT DISTINCT *
FROM dbo.sales;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }

-- CELL ********************

SELECT DISTINCT
sale_id,
customer_id,
product_id,
quantity,
sale_amount,
sale_date,
region
FROM dbo.sales;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }

-- CELL ********************

SELECT
s.sale_id,
s.sale_amount,
c.customer_name,
c.city
FROM dbo.sales s
INNER JOIN dbo.customers c
ON s.customer_id = c.customer_id;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }

-- CELL ********************

SELECT
s.sale_id,
s.sale_amount,
c.customer_name,
p.product_name,
p.category
FROM dbo.sales s
INNER JOIN dbo.customers c
ON s.customer_id = c.customer_id
INNER JOIN dbo.products p
ON s.product_id = p.product_id;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }

-- CELL ********************

SELECT *
FROM dbo.sales s
INNER JOIN dbo.customers c
ON s.customer_id = c.customer_id
INNER JOIN dbo.products p
ON s.product_id = p.product_id
ORDER BY s.sale_amount DESC;

-- METADATA ********************

-- META {
-- META   "language": "sparksql",
-- META   "language_group": "synapse_pyspark"
-- META }
