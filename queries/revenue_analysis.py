from db_utils import run_analysis

query = """
SELECT 
    strftime('%Y-%m', order_purchase_timestamp) AS month,
    ROUND(SUM(price), 2) AS revenue
FROM master_orders
WHERE order_status = 'delivered'
GROUP BY 1
ORDER BY 1;
"""

run_analysis(query, 'monthly_revenue.csv')