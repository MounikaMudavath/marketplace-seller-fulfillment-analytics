-- 1. Delivery SLA Delay Buckets vs. Customer Review Score (1-5 Scale)
SELECT
    CASE
        WHEN delay_days <= 0 THEN '1_On_Time'
        WHEN delay_days BETWEEN 0.1 AND 3.0 THEN '2_Late_1_to_3_Days'
        ELSE '3_Late_Over_3_Days'
    END AS sla_bucket,
    COUNT(*) AS delivered_orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS order_share_pct,
    ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM fact_orders o
JOIN dim_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
GROUP BY sla_bucket
ORDER BY sla_bucket;

-- 2. Category GMV, AOV, Freight Ratio & Cancellation Rate
SELECT
    p.product_category_name AS category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(i.price), 2) AS gmv,
    ROUND(AVG(i.price), 2) AS aov,
    ROUND(100.0 * SUM(i.freight_value) / SUM(i.price), 2) AS freight_to_gmv_pct,
    ROUND(100.0 * SUM(CASE WHEN o.order_status = 'canceled' THEN 1 ELSE 0 END) / COUNT(DISTINCT o.order_id), 2) AS cancel_rate_pct
FROM fact_order_items i
JOIN fact_orders o ON i.order_id = o.order_id
JOIN dim_products p ON i.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY cancel_rate_pct DESC;
