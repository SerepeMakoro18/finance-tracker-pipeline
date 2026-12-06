import sqlite3
import pandas as pd

LIMIT = 400


def extract(path):
    return pd.read_csv(path)


def transform(df):
    df["description"] = df["description"].str.strip()
    df["category"] = df["category"].str.title()
    df = df.drop_duplicates()
    df = df.dropna(subset=["amount"])
    return df


def load(df, conn):
    df.to_sql("spending", conn, if_exists="replace", index=False)


def report(conn):
    query = """
    SELECT category, SUM(ABS(amount)) AS spent
    FROM spending
    WHERE amount < 0
    GROUP BY category
    ORDER BY spent DESC
    """
    spent = pd.read_sql(query, conn)
    print(spent)
    for index, row in spent.iterrows():
        if row["spent"] > LIMIT:
            print(f"Warning: R{row['spent']:.0f} on {row['category']}, over your R{LIMIT} limit")


def main():
    conn = sqlite3.connect("project.db")
    raw = extract("my_spending.csv")
    cleaned = transform(raw)
    load(cleaned, conn)
    report(conn)
    conn.close()


main()