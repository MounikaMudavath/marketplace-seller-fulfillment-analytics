import os
import pandas as pd
from extract_and_prepare import load_or_generate_olist_star_schema
from load_and_model import get_postgres_engine, load_star_schema_to_postgres

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    sql_dir = os.path.join(base_dir, "sql")
    out_dir = os.path.join(base_dir, "output")
    os.makedirs(out_dir, exist_ok=True)

    print("1. Loading Olist Marketplace Star Schema Tables...")
    orders, items, reviews, products = load_or_generate_olist_star_schema(data_dir)

    print("2. Loading PostgreSQL [marketplace] Schema & Analytical Views...")
    engine = get_postgres_engine()
    load_star_schema_to_postgres(engine, orders, items, reviews, products, sql_dir)

    sla_df = pd.read_sql("SELECT * FROM marketplace.vw_sla_review_impact ORDER BY sla_bucket;", engine)
    pareto_df = pd.read_sql("SELECT * FROM marketplace.vw_seller_pareto ORDER BY late_orders DESC;", engine)
    cat_df = pd.read_sql("SELECT * FROM marketplace.vw_category_performance ORDER BY cancel_rate_pct DESC;", engine)

    sla_df.to_csv(os.path.join(out_dir, "olist_sla_review_impact.csv"), index=False)
    pareto_df.to_csv(os.path.join(out_dir, "olist_seller_pareto.csv"), index=False)
    cat_df.to_csv(os.path.join(out_dir, "olist_category_performance.csv"), index=False)

    print(f"\n3. Star-Schema Analysis Complete ({len(orders):,} Orders | GMV: {items['price'].sum():,.2f}):")
    print("\n   SLA Delay Impact on Review Score:")
    print(sla_df.to_string(index=False))
    print("\n   Seller Late-Delivery Concentration:")
    print(pareto_df.to_string(index=False))
    print("\n   Top 5 Categories by Cancellation Rate:")
    print(cat_df.head(5).to_string(index=False))
