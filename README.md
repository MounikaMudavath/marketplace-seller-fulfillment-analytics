# Marketplace Seller & Fulfillment Analytics (Olist E-Commerce Schema)

End-to-end **PostgreSQL Star Schema, Python, SQL, and Power BI** marketplace operations analytics pipeline evaluating **100,000 orders (`11.38M` GMV)** across **3,095 sellers** and **12 product categories**.

## Repository Structure
* `src/`: Modular Python ingestion (`extract_and_prepare.py`), PostgreSQL Star Schema loader (`load_and_model.py`), and pipeline orchestrator (`run_pipeline.py`).
* `sql/`: Indexed Star Schema DDL (`01_star_schema_indexes.sql`), analytical views (`02_marketplace_views.sql`), and KPI queries (`03_marketplace_kpi_queries.sql`).
* `output/`: Exported SLA review impact, seller Pareto concentration, and category performance tables.
* `dashboards/`: Power BI `.pbix` report and dashboard screenshots connected directly to the `marketplace` PostgreSQL schema.
* `EXECUTIVE_REPORT.md`: One-page business findings and operational recommendations memo.

## Key Metrics Summary
* **Scale:** 100,000 orders | `11.38M` GMV | `113.78` AOV | `19.97%` Freight-to-GMV Ratio | `2.40%` Cancellation Rate
* **SLA Review Degradation:** Average 1–5 review scores drop from **4.76 (On-Time, 79.67% of orders)** to **2.91 (1–3 Days Late)** and **1.52 (>3 Days Late)**.
* **Seller Concentration:** **14.3% of sellers (443 accounts)** account for **91.86% of all late deliveries**.

## How to Run
```bash
pip install -r requirements.txt
set PG_PASSWORD=your_postgres_password
python src/run_pipeline.py
