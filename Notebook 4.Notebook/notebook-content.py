# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "3c4bc72a-3600-4650-bbd5-c052ba5655ba",
# META       "default_lakehouse_name": "RetailLakehouse",
# META       "default_lakehouse_workspace_id": "9c2e3b3a-c09b-4dc5-a1f3-44d298a3ff7a",
# META       "known_lakehouses": [
# META         {
# META           "id": "3c4bc72a-3600-4650-bbd5-c052ba5655ba"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!
from pyspark.sql import SparkSession

sales_data = [
    (1, "Laptop", 70000),
    (2, "Phone", 35000),
    (3, "Tablet", 20000),
    (4, "Monitor", 15000),
    (5, "Keyboard", 5000)
]


columns = ["id", "product", "sales"]

sales_df = spark.createDataFrame(sales_data, columns)

sales_df.show()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
