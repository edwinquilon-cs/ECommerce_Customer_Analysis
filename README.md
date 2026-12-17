# E-Commerce Customer Analysis Using Big Data Technologies

**A Big Data analytics project using Python, Apache Spark, PySpark, and Spark SQL to analyze e-commerce customer transactions and generate business insights.**

## 1. Project Overview

E-commerce businesses generate large amounts of data from customer transactions, product purchases, payment methods, and purchase dates. Analyzing this information helps businesses understand customer behavior, identify purchasing trends, and make better business decisions.

This project demonstrates how Apache Spark and Spark SQL can process structured customer and transaction datasets using SQL queries and DataFrame operations.

The analysis focuses on customer spending, high-value purchases, customer information, and distributed data processing.

## 2. Technologies Used

- **Python** – Main programming language.
- **Apache Spark** – Distributed data processing framework.
- **PySpark** – Python interface for Apache Spark.
- **Spark SQL** – Querying and analyzing structured datasets.
- **DataFrames** – Data manipulation and transformation.
- **GitHub** – Source code management and project documentation.

## 3. Dataset Overview

The project uses two datasets:

**Customer Dataset**
- Customer ID
- Customer Name

**Transaction Dataset**
- Customer ID
- Product ID
- Product Category
- Purchase Amount
- Purchase Date
- Payment Mode

### Dataset Summary

| Metric | Result |
|---|---:|
| Total Customers | 100 |
| Total Transactions | 20,000 |
| Customer Dataset Fields | 2 |
| Transaction Dataset Fields | 6 |

## 4. Key Features and Analysis

### A. Top 10 Highest-Spending Customers

Uses SQL aggregation with `SUM()`, `GROUP BY`, and `ORDER BY` to identify customers with the highest total purchase amounts.

**Sample Results:**

| Customer ID | Total Purchase |
|---|---:|
| C089 | $241,455.33 |
| C060 | $240,330.68 |
| C023 | $232,437.98 |

**Business Value:** Helps businesses identify valuable customers and develop loyalty programs and targeted promotions.

### B. High-Value Purchase Analysis

Filters transactions with purchase amounts greater than $500 using the SQL `WHERE` condition.

**Sample Findings:**
- Highest displayed purchase: $2,000.00
- Customer ID: C054
- Product: Phone
- Other high-value purchases included Food and Furniture categories.

**Business Value:** Helps businesses examine expensive purchases and understand customer buying behavior.

### C. Customer and Transaction Data Integration

Uses an SQL `JOIN` operation to combine customer information with transaction records through the common `customer_id` field.

**Example Result:**

| Customer ID | Customer Name | Product | Category | Amount |
|---|---|---|---|---:|
| C054 | Customer 54 | P235 | Phone | $2,000.00 |

**Business Value:** Combines customer information with purchase history to support more detailed business analysis.

## 5. Data Processing and Optimization

The project demonstrates important Big Data processing concepts:

- **Filtering:** Selects transactions based on purchase amounts.
- **Aggregation:** Calculates total spending and summarizes transaction records.
- **Joining:** Combines related customer and transaction datasets.
- **Partitioning:** Can organize data by purchase date to improve query efficiency.
- **Caching:** Can retain frequently accessed data in memory for repeated operations.

### Big Data Challenges

Two important challenges in distributed processing include:

- **Data Skew:** Uneven data distribution can cause some processing tasks to take longer than others.
- **Network Latency:** Communication between distributed computers can increase processing time.

## 6. Project Results

The program successfully:

- Loaded 100 customer records.
- Processed 20,000 transaction records.
- Displayed dataset schemas.
- Identified the top 10 highest-spending customers.
- Filtered high-value purchases.
- Joined customer and transaction information.
- Executed Spark SQL queries successfully.

**Note:** Execution-time benchmarking was not included in the available results. No numerical performance improvement is claimed.

## 7. Getting Started

### Prerequisites

Make sure you have installed:

- Python 3
- Java compatible with your Apache Spark version
- PySpark

### Installation

**Step 1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/ECommerce_Customer_Analysis.git
```

**Step 2. Open the project folder**

```bash
cd ECommerce_Customer_Analysis
```

**Step 3. Install PySpark**

```bash
pip install pyspark
```

**Step 4. Run the program**

```bash
python ecommerce_analysis.py
```

## 8. Project Structure

```text
ECommerce_Customer_Analysis/
│
├── README.md
├── ecommerce_analysis.py
│
└── datasets/
    ├── customers.csv
    └── transactions.csv
```

*Note: Adjust the folder and filenames to match the actual files included in the repository.*

## 9. Future Improvements

Possible future enhancements include:

- Creating interactive dashboards for sales analysis.
- Analyzing monthly and yearly purchasing trends.
- Identifying the most profitable product categories.
- Comparing customer payment preferences.
- Implementing partitioning and caching performance benchmarks.
- Processing larger datasets using a distributed Spark cluster.

10. References and Documentation

Apache Spark. (n.d.). Spark SQL, DataFrames and Datasets Guide.

Balusamy, B., Abirami, R. N., Kadry, S., & Gandomi, A. H. (2021). Big data: Concepts, technology, and architecture. John Wiley & Sons.

Jeyaraj, R., Pugalendhi, G., & Paul, A. (2020). Big data with Hadoop MapReduce: A classroom approach. Apple Academic Press.

Mosharraf, S. I. M., & Adnan, M. A. (2022). Improving lookup and query execution performance in distributed Big Data systems using Cuckoo Filter. Journal of Big Data, 9, Article 12. https://doi.org/10.1186/s40537-022-00563-w

Project Category: Big Data Analytics | Data Engineering | E-Commerce Analytics

Author: Edwin Quilon

GitHub: edwinquilon-cs](https://github.com/edwinquilon-cs
