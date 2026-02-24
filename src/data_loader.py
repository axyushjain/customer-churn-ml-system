import pandas as pd
import psycopg2

# Load CSV
df = pd.read_csv("data/Telco-Customer-Churn.csv")

# Convert TotalCharges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="churn_db",
    user="postgres",
    password="9821523773",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO customers 
        (gender, senior_citizen, tenure, monthly_charges, total_charges, contract, churn)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        row['gender'],
        row['SeniorCitizen'],
        row['tenure'],
        row['MonthlyCharges'],
        row['TotalCharges'],
        row['Contract'],
        row['Churn']
    ))

conn.commit()
conn.close()

print("Data inserted successfully!")