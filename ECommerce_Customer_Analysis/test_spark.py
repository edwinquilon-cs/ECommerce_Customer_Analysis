
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ECommerceCustomerAnalysis") \
    .master("local[*]") \
    .getOrCreate()

print("PySpark is working successfully!")
print("Spark Version:", spark.version)

spark.stop()


