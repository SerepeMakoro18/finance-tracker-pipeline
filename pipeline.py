import sqlite3
import pandas as pd

# 1. Extract: read the raw data
df = pd.read_csv("data.csv")
print("Raw data:")
print(df)

# 2. Transform: make sure amount is a number
df["amount"] = df["amount"].astype(float)

# 3. Load: save into a SQLite database
conn = sqlite3.connect("project.db")
df.to_sql("transactions", conn, if_exists="replace", index=False)

# 4. Query with SQL
query = """
SELECT category, SUM(amount) AS total
FROM transactions
GROUP BY category
"""
result = pd.read_sql(query, conn)
print("\nTotals per category:")
print(result)

conn.close()