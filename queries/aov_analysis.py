from db_utils import run_analysis

query = """
SELECT 
    strftime('%Y-%m', order_purchase_timestamp) AS month,
    ROUND(SUM(price), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(price) / COUNT(DISTINCT order_id), 2) AS aov
FROM master_orders
WHERE order_status = 'delivered'
GROUP BY 1
ORDER BY 1;
"""

run_analysis(query, 'aov_analysis.csv')