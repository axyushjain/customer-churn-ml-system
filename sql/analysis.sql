-- Total Customers
SELECT COUNT(*) FROM customers;

-- Churn Rate
SELECT 
    SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS churn_rate
FROM customers;

-- Average Tenure by Contract
SELECT contract_type, AVG(tenure) AS avg_tenure
FROM customers
GROUP BY contract_type;