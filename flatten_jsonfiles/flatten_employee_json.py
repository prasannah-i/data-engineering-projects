from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Step 1: Create Spark session
spark = SparkSession.builder \
    .appName("FlattenEmployeeJSON") \
    .getOrCreate()

# Step 2: Read the JSON files
df = spark.read.json(["employee1.json", "employee2.json"], multiLine=True)

# Step 3: Flatten the address field
flattened_df = df.select(
    col("employee_id"),
    col("first_name"),
    col("last_name"),
    col("address.street").alias("street"),
    col("address.city").alias("city"),
    col("address.state").alias("state"),
    col("address.zip").alias("zip")
)

# Step 4: Show the data (for verification)
flattened_df.show()

# Step 5: Write to CSV
flattened_df.write.csv("output/flattened_employees_csv", header=True, 
mode="overwrite")

# Stop the Spark session
spark.stop()


