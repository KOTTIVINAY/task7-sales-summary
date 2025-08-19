# Task 7: Basic Sales Summary using Python + SQLite

## Objective
- Connect Python to an SQLite database
- Run SQL queries to get total quantity sold and revenue
- Print results and visualize using a simple bar chart

## Tools Used
- Python (sqlite3, pandas, matplotlib)
- SQLite

## Steps
1. Created `sales_data.db` with a sample `sales` table (product, quantity, price).
2. Wrote SQL query to calculate:
   - `SUM(quantity)` as total quantity
   - `SUM(quantity * price)` as revenue
   - Grouped by product
3. Imported results into pandas DataFrame.
4. Printed results and plotted a bar chart.

## SQL Query
```sql
SELECT product,
       SUM(quantity) AS total_qty,
       SUM(quantity * price) AS revenue
FROM sales
GROUP BY product;
```

## Results
| product     | total_qty | revenue |
|-------------|-----------|---------|
| Laptop      | 15        | 11350.0 |
| Phone       | 35        | 10650.0 |
| Tablet      | 20        | 4360.0  |
| Headphones  | 70        | 3850.0  |

## Chart
![Sales Chart](sales_chart.png)

## Deliverables
- `task7.py` → Python script
- `sales_data.db` → SQLite database with sales data
- `results.csv` → Query results
- `sales_chart.png` → Visualization
- `README.md` → Documentation
