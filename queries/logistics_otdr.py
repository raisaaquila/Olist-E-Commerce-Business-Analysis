from db_utils import run_analysis

query = """
SELECT 
    customer_state,
    COUNT(order_id) as total_shipments,
    ROUND(AVG(julianday(order_delivered_customer_date) - julianday(order_estimated_delivery_date)), 2) as avg_delay_days,
    SUM(CASE WHEN order_delivered_customer_date <= order_estimated_delivery_date THEN 1 ELSE 0 END) * 100.0 / COUNT(order_id) as on_time_delivery_rate_pct
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE order_status = 'delivered' 
  AND order_delivered_customer_date IS NOT NULL
GROUP BY 1
ORDER BY on_time_delivery_rate_pct DESC;
"""

run_analysis(query, 'logistics_otdr.csv')