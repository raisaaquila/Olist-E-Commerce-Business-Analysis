import pandas as pd
import sqlite3
import os

def run_analysis(query, output_filename):
    if not os.path.exists('results'):
        os.makedirs('results')
        
    conn = sqlite3.connect('olist_ecommerce.db')
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    output_path = os.path.join('results', output_filename)
    df.to_csv(output_path, index=False)
    print(f"Saved: {output_path}")
    return df