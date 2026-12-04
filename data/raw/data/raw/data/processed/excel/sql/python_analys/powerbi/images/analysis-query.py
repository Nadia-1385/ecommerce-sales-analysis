import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
conn=sqlite3.connect(
    r"C:\sales_analysis\sales_data.db"
)

# فروش هر محصول
query="""
    SELECT
    product, 
    SUM(
        quantity * unit_price*(1 - discount_percent / 100.0)
        ) AS product_sales
    FROM sales_data
    GROUP BY product
    ORDER BY product_sales DESC;
"""

product_sales = pd.read_sql_query(query,conn)
print(product_sales)

#فروش هر شهر
query="""
    SELECT
    city, 
    SUM(
        quantity * unit_price*(1 - discount_percent / 100.0)
        ) AS city_sales
    FROM sales_data
    GROUP BY city
    ORDER BY city_sales DESC;
"""

city_sales = pd.read_sql_query(query,conn)
print(city_sales)

#فروش ماهانه 

query = """
WITH parsed AS (
    SELECT
        *,
        instr(order_date, '/') AS slash1,
        instr(
            substr(order_date, instr(order_date, '/') + 1),
            '/'
        ) AS slash2
    FROM sales_data
),
converted AS (
    SELECT
        *,
        printf(
            '%04d-%02d-%02d',
            CAST(substr(order_date, slash1 + slash2 + 1) AS INTEGER),
            CAST(substr(order_date, 1, slash1 - 1) AS INTEGER),
            CAST(substr(order_date, slash1 + 1, slash2 - 1) AS INTEGER)
        ) AS new_date
    FROM parsed
)
SELECT
    strftime('%Y-%m', new_date) AS month,
    SUM(
        quantity * unit_price *
        (1 - discount_percent / 100.0)
    ) AS monthly_sales
FROM converted
GROUP BY month
ORDER BY month;
"""

monthly_sales = pd.read_sql_query(query, conn)

print(monthly_sales)

# رسم نمودار
plt.figure(figsize=(10,5))
plt.bar(
    monthly_sales["month"],
    monthly_sales["monthly_sales"]
)

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

conn.close()