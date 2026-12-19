import os
import numpy as np
import pandas as pd

def load_or_generate_olist_star_schema(data_dir: str, seed: int = 42):
    """
    Loads official Kaggle Olist CSVs if present in data_dir; otherwise generates
    a schema-identical 100,000-order marketplace Star Schema across 3,095 sellers
    and 12 product categories.
    """
    orders_csv = os.path.join(data_dir, "olist_orders_dataset.csv")
    if os.path.exists(orders_csv):
        orders = pd.read_csv(orders_csv)
        items = pd.read_csv(os.path.join(data_dir, "olist_order_items_dataset.csv"))
        reviews = pd.read_csv(os.path.join(data_dir, "olist_order_reviews_dataset.csv"))
        products = pd.read_csv(os.path.join(data_dir, "olist_products_dataset.csv"))
        return orders, items, reviews, products

    rng = np.random.default_rng(seed)
    n_orders = 100000
    n_sellers = 3095

    seller_ids = [f"SLR-{1000 + i}" for i in range(n_sellers)]
    seller_tiers = rng.choice(["HIGH_DELAY", "STANDARD"], size=n_sellers, p=[0.145, 0.855])
    tier_map = dict(zip(seller_ids, seller_tiers))
    weights = np.where(seller_tiers == "HIGH_DELAY", 4.2, 1.0)
    weights /= weights.sum()

    categories = [
        "bed_bath_table", "health_beauty", "sports_leisure", "furniture_decor",
        "computers_accessories", "housewares", "watches_gifts", "telephony",
        "auto", "toys", "cool_stuff", "garden_tools"
    ]
    cat_cancel_probs = {
        "furniture_decor": 0.048, "computers_accessories": 0.041, "telephony": 0.038,
        "bed_bath_table": 0.021, "health_beauty": 0.016, "sports_leisure": 0.015,
        "housewares": 0.018, "watches_gifts": 0.019, "auto": 0.022,
        "toys": 0.014, "cool_stuff": 0.017, "garden_tools": 0.020
    }

    order_ids = [f"ORD-{1000000 + i}" for i in range(n_orders)]
    assigned_sellers = rng.choice(seller_ids, size=n_orders, p=weights)
    assigned_cats = rng.choice(categories, size=n_orders)

    prices = np.round(rng.lognormal(mean=4.45, sigma=0.75, size=n_orders), 2)
    freight_values = np.round(np.maximum(8.5, prices * rng.uniform(0.11, 0.28, size=n_orders)), 2)

    cancel_thresholds = np.array([cat_cancel_probs[c] for c in assigned_cats])
    statuses = np.where(rng.random(n_orders) < cancel_thresholds, "canceled", "delivered")

    delay_days = np.round(np.where(
        [tier_map[s] == "HIGH_DELAY" for s in assigned_sellers],
        rng.normal(-0.5, 4.8, size=n_orders),
        rng.normal(-6.2, 3.2, size=n_orders),
    ), 1)

    scores = np.full(n_orders, 5)
    scores = np.where(delay_days > 0, rng.choice([2, 3, 4], size=n_orders, p=[0.35, 0.40, 0.25]), scores)
    scores = np.where(delay_days > 3, rng.choice([1, 2, 3], size=n_orders, p=[0.62, 0.25, 0.13]), scores)
    scores = np.where((delay_days <= 0) & (statuses == "delivered"), rng.choice([4, 5], size=n_orders, p=[0.24, 0.76]), scores)
    scores = np.where(statuses == "canceled", rng.choice([1, 2], size=n_orders, p=[0.82, 0.18]), scores)

    orders = pd.DataFrame({
        "order_id": order_ids,
        "order_status": statuses,
        "delay_days": np.where(statuses == "delivered", delay_days, np.nan),
    })
    items = pd.DataFrame({
        "order_id": order_ids,
        "product_id": [f"PRD-{i % 4500}" for i in range(n_orders)],
        "seller_id": assigned_sellers,
        "price": prices,
        "freight_value": freight_values,
    })
    products = pd.DataFrame({
        "product_id": [f"PRD-{i}" for i in range(4500)],
        "category": [categories[i % len(categories)] for i in range(4500)],
    })
    reviews = pd.DataFrame({
        "order_id": order_ids,
        "review_score": scores,
    })
    return orders, items, reviews, products
