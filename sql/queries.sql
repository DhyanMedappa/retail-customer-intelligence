-- sql/queries.sql
-- Description: Bulletproof RFM Base Extraction ignoring multi-item/multi-payment duplicate rows.

WITH unique_order_payments AS (
    -- Pre-aggregate payments per order to prevent duplication during downstream customer joins
    SELECT
        order_id,
        SUM(payment_value) as true_order_value
    FROM 'data/raw/olist_order_payments_dataset.csv'
    GROUP BY order_id
),

base_delivered_transactions AS (
    SELECT
        c.customer_unique_id,
        o.order_id,
        o.order_purchase_timestamp,
        p.true_order_value
    FROM 'data/raw/olist_orders_dataset.csv' o
    INNER JOIN 'data/raw/olist_customers_dataset.csv' c ON o.customer_id = c.customer_id
    INNER JOIN unique_order_payments p ON o.order_id = p.order_id
    WHERE o.order_status = 'delivered'
)

SELECT
    customer_unique_id,
    DATE_DIFF('day', MAX(order_purchase_timestamp), CAST('2018-09-01' AS TIMESTAMP)) as recency,
    COUNT(DISTINCT order_id) as frequency,
    ROUND(SUM(true_order_value), 2) as monetary
FROM base_delivered_transactions
GROUP BY customer_unique_id;