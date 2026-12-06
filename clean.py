import pandas as pd

df = pd.read_csv("messy.csv")
print("BEFORE:")
print(df)

df["description"] = df["description"].str.strip()
df["category"] = df["category"].str.title()
df = df.drop_duplicates()
df = df.dropna(subset=["amount"])

print("\nAFTER:")
print(df)

import sqlite3

conn = sqlite3.connect("project.db")
df.to_sql("clean_transactions", conn, if_exists="replace", index=False)
conn.close()
print("\nSaved to the database.")