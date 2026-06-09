# src/cleaning.py
import os
import duckdb
import pandas as pd

def run_rfm_etl():
    print(" Starting Production RFM ETL Pipeline...")
    
    # Ensure correct working directory context
    base_dir = "F:/retail_customer_intelligence"
    os.chdir(base_dir)
    
    # 1. Read the production SQL file
    sql_path = os.path.join(base_dir, "sql/queries.sql")
    if not os.path.exists(sql_path):
        raise FileNotFoundError(f"Missing SQL query template at: {sql_path}")
        
    with open(sql_path, 'r', encoding='utf-8') as f:
        rfm_query = f.read()
    
    # 2. Execute ingestion via DuckDB memory instance
    print("Querying raw files and computing aggregated metrics...")
    con = duckdb.connect()
    rfm_df = con.execute(rfm_query).df()
    
    # 3. Post-ETL Cleaning & Filtering
    print("Cleaning anomalies and applying business filters...")
    initial_count = len(rfm_df)
    
    # Strip extreme multi-thousand dollar outliers that warp K-Means distance matrices
    # Keeping the 99th percentile captures standard marketplace behavior
    monetary_cutoff = rfm_df['monetary'].quantile(0.99)
    rfm_df = rfm_df[rfm_df['monetary'] <= monetary_cutoff]
    
    print(f"Dropped {initial_count - len(rfm_df)} outlier rows (Above 99th percentile: ${monetary_cutoff:.2f})")
    
    # 4. Save clean analytics artifact
    output_path = os.path.join(base_dir, "data/processed/clean_rfm.csv")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    rfm_df.to_csv(output_path, index=False)
    print(f" Saved production-ready data to: {output_path}")

if __name__ == "__main__":
    run_rfm_etl()