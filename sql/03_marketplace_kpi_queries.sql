-- 1. SLA Review Degradation Ranking
SELECT * FROM marketplace.vw_sla_review_impact ORDER BY sla_bucket;

-- 2. Seller Late-Delivery Concentration (Pareto)
SELECT * FROM marketplace.vw_seller_pareto ORDER BY late_orders DESC;

-- 3. Top Categories by Cancellation Rate & Freight Burden
SELECT * FROM marketplace.vw_category_performance ORDER BY cancel_rate_pct DESC;
