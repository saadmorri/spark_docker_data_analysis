from pyspark.sql import SparkSession
from pyspark.sql.functions import col, desc, to_timestamp, month, hour
import time

# Start Spark session
spark = SparkSession.builder.appName("NYC311Analysis").getOrCreate()

# Read CSV dataset
df = spark.read.csv("/data/311.csv", header=True, inferSchema=True)

# Print schema
print("=== SCHEMA ===")
df.printSchema()

# Convert Created Date to timestamp
df = df.withColumn(
    "created_ts",
    to_timestamp(col("Created Date"), "MM/dd/yyyy hh:mm:ss a")
)

# Extract month and hour
df = df.withColumn("month", month("created_ts"))
df = df.withColumn("hour", hour("created_ts"))

# Q1: Top complaint types
print("=== Q1: Top complaint types ===")
df.groupBy("Complaint Type").count().orderBy(desc("count")).show(10, truncate=False)

# Q2: Top agencies
print("=== Q2: Top agencies ===")
df.groupBy("Agency").count().orderBy(desc("count")).show(10, truncate=False)

# Q3: Requests per month
print("=== Q3: Requests per month ===")
df.groupBy("month").count().orderBy("month").show()

# Q4: Requests per borough
print("=== Q4: Requests per borough ===")
df.groupBy("Borough").count().orderBy(desc("count")).show(truncate=False)

# Q5: Requests by hour
print("=== Q5: Requests by hour ===")
df.groupBy("hour").count().orderBy("count").show()

# Spark SQL part
df.createOrReplaceTempView("requests")

print("=== Q6: Requests by borough using Spark SQL ===")
spark.sql("""
    SELECT Borough, COUNT(*) AS total_requests
    FROM requests
    GROUP BY Borough
    ORDER BY total_requests DESC
""").show(truncate=False)

# Save Parquet output
df.write.mode("overwrite").parquet("/data/output_parquet")
print("Saved Parquet file to /data/output_parquet")

# Keep app visible briefly in Spark UI
time.sleep(20)

spark.stop()