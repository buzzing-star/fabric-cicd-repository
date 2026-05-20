# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "b389b4f6-00e6-45c9-b572-994b6254ca5f",
# META       "default_lakehouse_name": "Snehasis_LH",
# META       "default_lakehouse_workspace_id": "9c2e3b3a-c09b-4dc5-a1f3-44d298a3ff7a",
# META       "known_lakehouses": [
# META         {
# META           "id": "b389b4f6-00e6-45c9-b572-994b6254ca5f"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df = spark.read.format("csv").option("header","true").load("Files/File/AdventureWorks_Calendar.csv")
# df now is a Spark DataFrame containing CSV data from "Files/File/AdventureWorks_Calendar.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
