from pyspark.sql import SparkSession

# Step 1: Create Spark session
spark = SparkSession.builder \
    .appName("CSVtoJSON") \
    .getOrCreate()

# Step 2: Read the CSV file
csv_df = spark.read.csv(
    "output/flattened_employees_csv",
    header=True,
    inferSchema=True
)

# Optional: Show to verify
csv_df.show()
csv_df.printSchema()

# Step 3: Write to JSON
csv_df.write.json("output/flattened_employee_json", mode="overwrite")

print("CSV to JSON conversion completed successfully!")

# Step 4: Stop Spark session
spark.stop()


