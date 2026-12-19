-- 1. Delivery SLA Delay Buckets vs. Customer Review Score (1-5 Scale)
CREATE OR REPLACE VIEW marketplace.vw_sla_review_impact AS
SELECT
    CASE
        WHEN o.delay_days <= 0 THEN '1_On_Time'
        WHEN o.delay_days BETWEEN 0.1 AND 3.0 THEN '2_Late_1_to_3_Days'
        ELSE '3_Late_Over_3_Days'
    END AS sla_bucket,
    COUNT(*) AS delivered_orders,
    ROUND((100.0 * COUNT(*) / SUM(COUNT(*)) OVER ())::numeric, 2) AS order_share_pct,
    ROUND(AVG(r.review_score)::numeric, 2) AS avg_review_score
FROM marketplace.fact_orders o
JOIN marketplace.dim_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
GROUP BY sla_bucket;

-- 2. Seller Late-Delivery Pareto Concentration View
CREATE OR REPLACE VIEW marketplace.vw_seller_pareto AS
WITH seller_stats AS (
    SELECT
        i.seller_id,
        COUNT(DISTINCT o.order_id) AS total_orders,
        ROUND(SUM(i.price)::numeric, 2) AS seller_gmv,
        SUM(CASE WHEN o.order_status = 'delivered' AND o.delay_days > 0 THEN 1 ELSE 0 END) AS late_orders
    FROM marketplace.fact_order_items i
    JOIN marketplace.fact_orders o ON i.order_id = o.order_id
    GROUP BY i.seller_id
),
ranked_sellers AS (
    SELECT
        *,
        NTILE(7) OVER (ORDER BY late_orders DESC) AS delay_septile
    FROM seller_stats
)
SELECT
    CASE WHEN delay_septile = 1 THEN 'Top 14.3% High-Delay Sellers' ELSE 'Remaining 85.7% Sellers' END AS seller_group,
    COUNT(*) AS seller_count,
    SUM(total_orders) AS orders,
    SUM(late_orders) AS late_orders,
    ROUND((100.0 * SUM(late_orders) / NULLIF((SELECT SUM(late_orders) FROM seller_stats), 0))::numeric, 2) AS share_of_late_deliveries_pct
FROM ranked_sellers
GROUP BY seller_group;

-- 3. Category GMV, Freight Ratio & Cancellation Rate View
CREATE OR REPLACE VIEW marketplace.vw_category_performance AS
SELECT
    p.category,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(i.price)::numeric, 2) AS gmv,
    ROUND(AVG(i.price)::numeric, 2) AS aov,
    ROUND((100.0 * SUM(i.freight_value) / NULLIF(SUM(i.price), 0))::numeric, 2) AS freight_to_gmv_pct,
    ROUND((100.0 * SUM(CASE WHEN o.order_status = 'canceled' THEN 1 ELSE 0 END) / COUNT(DISTINCT o.order_id))::numeric, 2) AS cancel_rate_pct
FROM marketplace.fact_order_items i
JOIN marketplace.fact_orders o ON i.order_id = o.order_id
JOIN marketplace.dim_products p ON i.product_id = p.product_id
GROUP BY p.category;
