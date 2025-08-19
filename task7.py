# Task 7: Basic Sales Summary using Python + SQLite

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to database (create if not exists)
conn = sqlite3.connect("sales_data.db")

# Run SQL query
query = """
SELECT product,
       SUM(quantity) AS total_qty,
       SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""

df = pd.read_sql_query(query, conn)
print(df)

# Plot bar chart
df.plot(kind='bar', x='product', y='revenue', legend=False, color="skyblue")
plt.title("Revenue by Product")
plt.ylabel("Revenue ($)")
plt.xlabel("Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()
