# JSON Flattening using Apache Spark (PySpark)

# Project Overview

This project demonstrates how to **flatten nested JSON data** using
**Apache Spark (PySpark)**.

# Objectives

-   Create project structure
-   Load nested JSON data
-   Flatten complex fields (Struct & Array)
-   Convert flattened data → CSV
-   Convert CSV → JSON
-   Export processed output

------------------------------------------------------------------------

# Project Structure

    flatten_json/
    │
    ├── employee1.json
    ├── employee2.json
    ├── flatten_employee_json.py
    ├── employee_csv_to_json.py
    ├── README.md
    │
    └── output/
          ├── flattened_employee_csv/
          └── flattened_employee_json/

------------------------------------------------------------------------

# Step 1 --- Create Project Folder

``` bash
mkdir flatten_json
cd flatten_json
```

------------------------------------------------------------------------

# Step 2 --- Create JSON Input Files

# employee1.json

Contains employee data with nested address structure.

# employee2.json

Additional employee dataset with same schema.

------------------------------------------------------------------------

# Step 3 --- Flatten JSON using PySpark

Run:

``` bash
spark-submit flatten_employee_json.py
```

# What Flattening Does

Before (Nested):

    address
     ├── street
     ├── city
     ├── state
     └── zip

After (Flattened):

    street | city | state | zip

------------------------------------------------------------------------

# Step 4 --- Convert CSV to JSON

Run:

``` bash
spark-submit employee_csv_to_json.py
```

------------------------------------------------------------------------

# Requirements

-   Python 3.x
-   Java JDK 8 or 11
-   Apache Spark
-   PySpark

------------------------------------------------------------------------

# Installation

# Install Python

``` bash
brew install python
```

# Install Java

``` bash
brew install openjdk@11
```

# Install Apache Spark

``` bash
brew install apache-spark
```

# Create Virtual Environment

``` bash
python3 -m venv spark_env
source spark_env/bin/activate
pip install pyspark
```

------------------------------------------------------------------------

# Running the Project

``` bash
spark-submit flatten_employee_json.py
spark-submit employee_csv_to_json.py
```

------------------------------------------------------------------------

# Output Structure

    output/
     ├── flattened_employee_csv/
     │      ├── part-00000.csv
     │      └── _SUCCESS
     │
     └── flattened_employee_json/
            ├── part-00000.json
            └── _SUCCESS

------------------------------------------------------------------------

# Example Output

# CSV

  employee_id   first_name   last_name   street        city          state   zip
  ------------- ------------ ----------- ------------- ------------- ------- -------
  1             John         Doe         123 Main St   Springfield   IL      62701

# JSON

    {"employee_id":1,"first_name":"John","last_name":"Doe","street":"123 Main St","city":"Springfield","state":"IL","zip":"62701"}

------------------------------------------------------------------------

# Important Concepts

# SparkSession

Entry point for Spark applications.

``` python
SparkSession.builder.appName().getOrCreate()
```

# Flatten Concept

    STRUCT → Columns
    ARRAY → Rows (explode)

# DataFrame Operations

``` python
df.show()
df.printSchema()
```

# Writing Output

``` python
df.write.csv()
df.write.json()
```

------------------------------------------------------------------------

# Notes

-   Spark writes distributed `part-*` files.
-   `_SUCCESS` indicates successful job execution.
-   Flattening prepares data for analytics and BI tools.

------------------------------------------------------------------------

# Learning Outcome

After completing this project you will understand:

✅ Nested JSON structure\
✅ Struct flattening in PySpark\
✅ DataFrame transformations\
✅ CSV → JSON conversion\
✅ Spark job execution using spark-submit\
✅ Real Data Engineering workflow




