# 📊 Retail Customer Intelligence System
> End-to-end ML system segmenting 92k+ customers into actionable business groups using RFM + KMeans

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35-FF4B4B)](https://streamlit.io/)

## 🚀 Live Demo

Built using **Streamlit** + **Plotly** - transforms raw clusters into business intelligence:

![Dashboard](reports/figures/dashboard.png)

**Run locally:** `streamlit run dashboard/app.py`

---

## 🎯 Business Problem

E-commerce companies lose millions failing to:
- Identify which 3% of customers drive 40%+ revenue
- Detect high-value customers before they churn
- Target campaigns beyond "spray and pray" emails

**This project solves it** with data-driven segmentation on 99k real Olist marketplace orders.

---

## ⚙️ Methodology

| Stage | Details |
| --- | --- |
| **1. Data Processing** | Merged 7 relational tables → 92,423 customer-level records. DuckDB for joins. |
| **2. RFM Engineering** | Recency: Days since last order. Frequency: Total orders. Monetary: Total spend |
| **3. ML Clustering** | Log-transform + StandardScaler → KMeans. k=4 selected via silhouette score = 0.51 |
| **4. Business Mapping** | Mapped clusters to: VIP 👑, High-Value Churned 💰, New 🆕, Lost 💀 |

---

## 📊 Results & Business Impact

### 1. Segment Distribution - 92k customers classified
![Segment Distribution](reports/figures/segment_distribution.png)

**Key finding:** 39,369 Lost Customers vs only 2,734 VIPs. Classic 80/20 rule.

### 2. Revenue at Risk Analysis  
![Segment Breakdown](reports/figures/segment_breakdown.png)

**Key finding:** 33,810 High-Value Churned customers = $8.4M revenue proxy at risk. Primary retention target.

### 3. Customer Behavior Patterns
![RFM Scatter](reports/figures/rfm_scatter.png)

**Key finding:** Recency < 90 days + Monetary > $300 = VIP zone. Clear targeting rule for campaigns.

---

## 📈 Key Business Insights

1. **VIPs are 2.96% of base** but highest monetary value. Launch loyalty program.
2. **High-Value Churned = 36.6%** of customers who spent $248 avg but inactive 277+ days. Win-back ROI > new acquisition.
3. **New Customers = 17.9%**. Convert to 2nd purchase within 60 days or lose them.
4. **Recency beats Frequency** as churn predictor. Model confirms business intuition.

---

## 🛠 Tech Stack

**ML & Data:** Python, Pandas, NumPy, Scikit-learn, DuckDB  
**Visualization:** Plotly, Matplotlib, Streamlit  
**Engineering:** Git, Modular `src/` pipeline

---

## 📁 Project Structure

```text
retail_customer_intelligence/
│
├── data/processed/        # final_segmented_customers.csv
├── src/                   # rfm_feature_engineering.py, clustering.py, segment_mapping.py
├── dashboard/app.py       # Streamlit app
├── notebooks/             # EDA + model validation
├── sql/                   # DuckDB transformation queries
├── reports/figures/       # All PNG exports for README
└── requirements.txt