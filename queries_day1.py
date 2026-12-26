import sqlite3
import pandas as pd

# Create database
conn = sqlite3.connect(':memory:')
cursor = conn.cursor()

# Create sales table
cursor.execute('''
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
''')

# Insert records
cursor.executemany(
    "INSERT INTO sales VALUES (?,?,?,?,?,?,?)",
    [
        (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
        (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
        (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
        (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
        (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
        (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
        (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
        (8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
        (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
        (10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
        (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
        (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
    ]
)

conn.commit()

#query-1
q1 = pd.read_sql("SELECT * FROM sales", conn)
print("\nQuery 1: All Sales")
print(q1)

#query-2
q2 = pd.read_sql(
    "SELECT product, amount FROM sales", conn
)
print("\nQuery 2: Product and Amount")
print(q2)

#query-3
q3 = pd.read_sql(
    "SELECT * FROM sales WHERE amount > 40000", conn
)
print("\nQuery 3: Sales Above 40000")
print(q3)

#query-4
q4 = pd.read_sql(
    """SELECT * FROM sales
       WHERE region = 'North' AND amount > 40000""",
    conn
)
print("\nQuery 4: AND Operator")
print(q4)

#query-5
q5 = pd.read_sql(
    """SELECT * FROM sales
       WHERE region = 'North' OR region = 'South'""",
    conn
)
print("\nQuery 5: OR Operator")
print(q5)

#query-6
q6 = pd.read_sql(
    "SELECT * FROM sales WHERE NOT region = 'East'",
    conn
)
print("\nQuery 6: NOT Operator")
print(q6)

#query-7
q7 = pd.read_sql(
    "SELECT * FROM sales WHERE product LIKE 'L%'",
    conn
)
print("\nQuery 7: LIKE Operator")
print(q7)

#query-8
q8 = pd.read_sql(
    """SELECT * FROM sales
       WHERE product IN ('Laptop', 'Phone')""",
    conn
)
print("\nQuery 8: IN Operator")
print(q8)

#query-9
q9 = pd.read_sql(
    """SELECT * FROM sales
       WHERE amount BETWEEN 30000 AND 50000""",
    conn
)
print("\nQuery 9: BETWEEN Operator")
print(q9)

#query-10
q10 = pd.read_sql(
    "SELECT * FROM sales WHERE discount IS NULL",
    conn
)
print("\nQuery 10: IS NULL Operator")
print(q10)


#Exporting the csv file
# Export North region sales
north_sales = pd.read_sql(
    "SELECT * FROM sales WHERE region = 'North'",
    conn
)

north_sales.to_csv("north_sales.csv", index=False)

print("CSV file exported successfully!")

conn.close()
