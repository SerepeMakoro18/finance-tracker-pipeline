import sqlite3
import pandas as pd

conn = sqlite3.connect("project.db")

query = """
SELECT category, COUNT(*) AS transactions_each_category_has 
FROM clean_transactions
GROUP BY amount
"""

print(pd.read_sql(query, conn))
conn.close()