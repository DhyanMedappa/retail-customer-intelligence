import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def run_rfm():
    print("Starting RFM clustering pipeline...")
    df = pd.read_csv("data/processed/clean_rfm.csv")

    X = df[['recency', 'frequency', 'monetary']]
    X = np.log1p(X)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    df['cluster'] = kmeans.fit_predict(X_scaled)

    # STEP 2: Add this summary block right after clustering
    summary = df.groupby('cluster').agg(
        customers=('customer_unique_id', 'count'),
        recency=('recency', 'mean'),
        frequency=('frequency', 'mean'),
        monetary=('monetary', 'mean')
    ).round(2)

    print("\n=== CLUSTER SUMMARY ===")
    print(summary)
    print("\nDone:", df['cluster'].value_counts())

    df.to_csv("data/processed/rfm_clustered.csv", index=False)
    print("Saved: data/processed/rfm_clustered.csv")

if __name__ == "__main__":
    run_rfm()