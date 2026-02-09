import pandas as pd
import sqlite3
import os

DB_NAME = 'olist_ecommerce.db'
DATA_FOLDER = 'data'

conn = sqlite3.connect(DB_NAME)

for filename in os.listdir(DATA_FOLDER):
    if filename.endswith('.csv'):
        table_name = filename.replace('olist_', '').replace('_dataset', '').replace('.csv', '')
        file_path = os.path.join(DATA_FOLDER, filename)
        df = pd.read_csv(file_path)
        df.to_sql(table_name, conn, if_exists='replace', index=False)

master_view_sql = """
CREATE VIEW IF NOT EXISTS master_orders AS
SELECT 
    o.order_id, o.customer_id, o.order_purchase_timestamp, o.order_status,
    oi.price, oi.freight_value, p.payment_type,
    c.customer_city, c.customer_state,
    t.product_category_name_english AS category
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN order_payments p ON o.order_id = p.order_id
JOIN products pr ON oi.product_id = pr.product_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN product_category_name_translation t ON pr.product_category_name = t.product_category_name;
"""

conn.execute(master_view_sql)
conn.close()