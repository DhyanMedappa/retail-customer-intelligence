import pandas as pd
import os

def map_segments():
    print("Mapping clusters to business segments...")

    base_dir = "F:/retail_customer_intelligence"
    input_path = os.path.join(base_dir, "data/processed/rfm_clustered.csv")
    output_path = os.path.join(base_dir, "data/processed/final_segmented_customers.csv")

    df = pd.read_csv(input_path)

    # BUSINESS LOGIC MAPPING (based on real cluster behavior)
    cluster_map = {
        0: "Lost Customers",
        1: "High-Value Churned",
        2: "VIP / Loyal Customers",
        3: "New Customers"
    }

    df["segment"] = df["cluster"].map(cluster_map)

    # sanity check
    print("\n=== SEGMENT DISTRIBUTION ===")
    print(df["segment"].value_counts())

    df.to_csv(output_path, index=False)
    print(f"\nSaved final dataset → {output_path}")

if __name__ == "__main__":
    map_segments()