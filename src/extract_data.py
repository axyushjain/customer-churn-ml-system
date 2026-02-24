import pandas as pd
import psycopg2

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="churn_db",
    user="postgres",
    password="9821523773",
    host="localhost",
    port="5432"
)

# Write SQL query
query = "SELECT * FROM customers;"

# Load into pandas
df = pd.read_sql(query, conn)

conn.close()

print("Data extracted successfully!")
print(df.head())
df.to_csv("data/cleaned_from_sql.csv", index=False)