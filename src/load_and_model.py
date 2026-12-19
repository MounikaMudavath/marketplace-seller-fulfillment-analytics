import os
import pandas as pd
from urllib.parse import quote_plus
from sqlalchemy import create_engine, text

def get_postgres_engine():
    user = os.getenv("PG_USER", "postgres")
    password = quote_plus(os.getenv("PG_PASSWORD", "YOUR_PASSWORD"))
    host = os.getenv("PG_HOST", "localhost")
    port = os.getenv("PG_PORT", "5432")
    db = os.getenv("PG_DB", "analytics_portfolio")
    return create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")

def load_star_schema_to_postgres(engine, orders, items, reviews, products, sql_dir: str):
    with engine.begin() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS marketplace;"))
        conn.execute(text("DROP VIEW IF EXISTS marketplace.vw_sla_review_impact CASCADE;"))
        conn.execute(text("DROP VIEW IF EXISTS marketplace.vw_seller_pareto CASCADE;"))
        conn.execute(text("DROP VIEW IF EXISTS marketplace.vw_category_performance CASCADE;"))

    orders.to_sql("fact_orders", engine, schema="marketplace", if_exists="replace", index=False)
    items.to_sql("fact_order_items", engine, schema="marketplace", if_exists="replace", index=False)
    reviews.to_sql("dim_reviews", engine, schema="marketplace", if_exists="replace", index=False)
    products.to_sql("dim_products", engine, schema="marketplace", if_exists="replace", index=False)

    with open(os.path.join(sql_dir, "01_star_schema_indexes.sql"), "r", encoding="utf-8") as f:
        ddl_sql = f.read()
    with open(os.path.join(sql_dir, "02_marketplace_views.sql"), "r", encoding="utf-8") as f:
        views_sql = f.read()

    with engine.begin() as conn:
        conn.execute(text(ddl_sql))
        conn.execute(text(views_sql))
