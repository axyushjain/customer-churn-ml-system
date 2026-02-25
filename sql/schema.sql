CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    gender VARCHAR(10),
    senior_citizen INT,
    tenure INT,
    monthly_charges FLOAT,
    total_charges FLOAT,
    contract_type VARCHAR(20),
    churn VARCHAR(5)
);