# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "0856a1d1-c297-46bb-b419-fe3949613bba",
# META       "default_lakehouse_name": "santhosh_tgt",
# META       "default_lakehouse_workspace_id": "9c2e3b3a-c09b-4dc5-a1f3-44d298a3ff7a",
# META       "known_lakehouses": [
# META         {
# META           "id": "0856a1d1-c297-46bb-b419-fe3949613bba"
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

df = spark.read.format("csv").option("header","true").load("Files/sample/Raw/customers.csv")
# df now is a Spark DataFrame containing CSV data from "Files/sample/Raw/customers.csv".
display(df)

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
