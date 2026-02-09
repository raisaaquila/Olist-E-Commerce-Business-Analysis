from db_utils import run_analysis

query = """
WITH user_category AS (
    SELECT 
        c.customer_unique_id,
        m.category,
        COUNT(m.order_id) as orders_per_cat
    FROM master_orders m
    JOIN customers c ON m.customer_id = c.customer_id
    GROUP BY 1, 2
)
SELECT 
    category,
    COUNT(customer_unique_id) as total_customers,
    SUM(CASE WHEN orders_per_cat > 1 THEN 1 ELSE 0 END) as repeat_customers,
    ROUND(SUM(CASE WHEN orders_per_cat > 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(customer_unique_id), 2) as cat_retention_rate
FROM user_category
GROUP BY 1
ORDER BY cat_retention_rate DESC
LIMIT 10;
"""

run_analysis(query, 'category_retention.csv')