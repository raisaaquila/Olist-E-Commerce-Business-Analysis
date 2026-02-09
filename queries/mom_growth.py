from db_utils import run_analysis

query = """
WITH monthly_sales AS (
    SELECT 
        strftime('%Y-%m', order_purchase_timestamp) AS month,
        SUM(price) AS revenue
    FROM master_orders
    WHERE order_status = 'delivered'
    GROUP BY 1
)
SELECT 
    month,
    revenue,
    ROUND(((revenue - LAG(revenue) OVER (ORDER BY month)) / LAG(revenue) OVER (ORDER BY month)) * 100, 2) AS mom_growth_pct
FROM monthly_sales;
"""

run_analysis(query, 'mom_growth.csv')