import pandas as pd


def is_big_expense(amount):
    return amount < -300


def clean(df):
    df["description"] = df["description"].str.strip()
    df["category"] = df["category"].str.title()
    df = df.drop_duplicates()
    df = df.dropna(subset=["amount"])
    return df


raw = pd.read_csv("messy.csv")
cleaned = clean(raw)
cleaned["big_expense"] = cleaned["amount"].apply(is_big_expense)

print(cleaned)