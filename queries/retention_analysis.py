from db_utils import run_analysis

query = """
WITH customer_orders AS (
    SELECT 
        customer_unique_id,
        COUNT(order_id) as order_count
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    GROUP BY 1
)
SELECT 
    COUNT(*) as total_customers,
    SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) as repeat_customers,
    ROUND(CAST(SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) as repeat_purchase_rate_pct
FROM customer_orders;
"""

run_analysis(query, 'retention_metrics.csv')