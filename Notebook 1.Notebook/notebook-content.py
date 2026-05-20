# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "a3473a64-c828-493d-8c66-9f77450dd062",
# META       "default_lakehouse_name": "tavantLH",
# META       "default_lakehouse_workspace_id": "9c2e3b3a-c09b-4dc5-a1f3-44d298a3ff7a",
# META       "known_lakehouses": [
# META         {
# META           "id": "a3473a64-c828-493d-8c66-9f77450dd062"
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

df = spark.read.format("csv").option("header","true").load("Files/sample_datasets/city_safety_seattle.csv")
# df now is a Spark DataFrame containing CSV data from "Files/sample_datasets/city_safety_seattle.csv".
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

notebookutils.session()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

notebookutils.session.stop()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
