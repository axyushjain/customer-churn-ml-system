CREATE VIEW churn_summary AS
SELECT contract_type,
       COUNT(*) AS total_customers,
       SUM(CASE WHEN churn='Yes' THEN 1 ELSE 0 END) AS churn_count
FROM customers
GROUP BY contract_type;