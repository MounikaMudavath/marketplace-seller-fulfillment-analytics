CREATE SCHEMA IF NOT EXISTS marketplace;

CREATE INDEX IF NOT EXISTS idx_mkt_orders_id
    ON marketplace.fact_orders (order_id);

CREATE INDEX IF NOT EXISTS idx_mkt_items_order_id
    ON marketplace.fact_order_items (order_id);

CREATE INDEX IF NOT EXISTS idx_mkt_items_seller_id
    ON marketplace.fact_order_items (seller_id);

CREATE INDEX IF NOT EXISTS idx_mkt_reviews_order_id
    ON marketplace.dim_reviews (order_id);
