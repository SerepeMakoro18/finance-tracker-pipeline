# Personal Finance Tracker (Data Pipeline)

A small data pipeline built with Python, pandas and SQLite.

## What it does
1. **Extract:** reads spending data from a CSV file
2. **Transform:** cleans it (trims spaces, fixes category names, removes duplicates and missing amounts)
3. **Load:** saves it into a SQLite database
4. **Report:** uses SQL to total spending per category and warns when a category goes over a limit

## How to run
    pip install pandas
    python tracker.py

## Tech
Python, pandas, SQL (SQLite)