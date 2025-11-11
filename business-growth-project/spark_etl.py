# Spark ETL Pipeline
# This module handles data extraction, transformation, and loading

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, avg, count

def create_spark_session(app_name="BusinessGrowthETL"):
    """Create and return a Spark session."""
    return SparkSession.builder \
        .appName(app_name) \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()

def load_data(spark, file_path):
    """Load CSV data into a Spark DataFrame."""
    return spark.read \
        .option("header", "true") \
        .option("inferSchema", "true") \
        .csv(file_path)

def transform_transactions(transactions_df):
    """Transform transaction data."""
    return transactions_df \
        .filter(col("amount") > 0) \
        .groupBy("business_id") \
        .agg(
            sum("amount").alias("total_revenue"),
            avg("amount").alias("avg_transaction"),
            count("*").alias("transaction_count")
        )

if __name__ == "__main__":
    spark = create_spark_session()
    print("Spark ETL Pipeline initialized")
