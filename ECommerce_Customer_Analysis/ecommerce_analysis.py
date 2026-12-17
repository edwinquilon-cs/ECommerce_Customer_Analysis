
from pyspark.sql import SparkSession

# Start Spark only once
spark = SparkSession.builder \
    .appName("ECommerceCustomerAnalysis") \
    .master("local[*]") \
    .getOrCreate()

# Load transaction dataset
transactions = spark.read.csv(
    "transactions.csv",
    header=True,
    inferSchema=True
)

# Load customer dataset
customers = spark.read.csv(
    "customers.csv",
    header=True,
    inferSchema=True
)

# Display dataset information
print("\n===== TRANSACTION DATASET =====")
transactions.printSchema()
transactions.show(5)

print("\n===== CUSTOMER DATASET =====")
customers.printSchema()
customers.show(5)

print("\nTotal transactions:", transactions.count())
print("Total customers:", customers.count())

# Register SQL tables
transactions.createOrReplaceTempView("transactions")
customers.createOrReplaceTempView("customers")

# QUERY 1: Top 10 customers
print("\n===== QUERY 1: TOP 10 CUSTOMERS =====")

top_customers = spark.sql("""
    SELECT customer_id,
           SUM(purchase_amount) AS total_purchase
    FROM transactions
    GROUP BY customer_id
    ORDER BY total_purchase DESC
    LIMIT 10
""")

top_customers.show()

# QUERY 2: High-value purchases
print("\n===== QUERY 2: HIGH-VALUE PURCHASES =====")

high_value_purchases = spark.sql("""
    SELECT customer_id,
           product_id,
           category,
           purchase_amount
    FROM transactions
    WHERE purchase_amount > 500
    ORDER BY purchase_amount DESC
""")

high_value_purchases.show(10)

# Stop Spark only after all operations
# QUERY 3: JOIN CUSTOMER AND TRANSACTION DATA
print("\n===== QUERY 3: CUSTOMER PURCHASE JOIN =====")

customer_purchases = spark.sql("""
    SELECT c.customer_id,
           c.customer_name,
           t.product_id,
           t.category,
           t.purchase_amount
    FROM customers c
    JOIN transactions t
      ON c.customer_id = t.customer_id
    ORDER BY t.purchase_amount DESC
""")

customer_purchases.show(10)

# Stop Spark after all queries
# QUERY 3: JOIN CUSTOMER AND TRANSACTION DATA
print("\n===== QUERY 3: CUSTOMER PURCHASE JOIN =====")

customer_purchases = spark.sql("""
    SELECT c.customer_id,
           c.customer_name,
           t.product_id,
           t.category,
           t.purchase_amount
    FROM customers c
    JOIN transactions t
      ON c.customer_id = t.customer_id
    ORDER BY t.purchase_amount DESC
""")

customer_purchases.show(10)

# Stop Spark after all queries
spark.stop()
