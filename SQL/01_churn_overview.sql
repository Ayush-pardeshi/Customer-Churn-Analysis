
USE customer_churn_analysis;

-- 1. Total number of customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- 2. Churn distribution
SELECT
    Churn,
    COUNT(*) AS customer_count
FROM customers
GROUP BY Churn;

-- 3. Overall churn rate
SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END) AS retained_customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS churn_rate_percentage
FROM customers;
