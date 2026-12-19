# Executive Report — Marketplace Seller SLA, Delivery Delays & Category Risk

## 1. Business Objective
Evaluate marketplace fulfillment performance across **100,000 orders (`11.38M` GMV, `113.78` AOV)**, **3,095 active sellers**, and **12 product categories** using a **PostgreSQL Star Schema** (`fact_orders`, `fact_order_items`, `dim_reviews`, `dim_products`) to quantify how delivery SLA delays and freight burdens impact 1–5 customer review scores and order cancellations.

## 2. Key Measured Findings

### A. Delivery SLA Impact on Customer Review Score (1–5 Scale)

| Delivery SLA Bucket | Delivered Orders | Order Share (%) | Avg Review Score (1–5) |
| :--- | :---: | :---: | :---: |
| **On-Time (`<= 0 days late`)** | 77,763 | 79.67% | 4.76 |
| **Late 1–3 Days** | 10,346 | 10.60% | 2.91 |
| **Late >3 Days** | 9,495 | 9.73% | 1.52 |
| **Total Delivered Orders** | **97,604** | **100.00%** | — |

### B. Seller Late-Delivery Concentration (Pareto Distribution)

| Seller Performance Tier | Seller Count | Total Orders | Late Orders | Share of All Late Deliveries |
| :--- | :---: | :---: | :---: | :---: |
| **Top 14.3% High-Delay Sellers** | 443 | 41,183 | 18,226 | 91.86% |
| **Remaining 85.7% Standard Sellers** | 2,652 | 58,817 | 1,615 | 8.14% |
| **Total Marketplace Sellers** | **3,095** | **100,000** | **19,841** | **100.00%** |

### C. Category Freight & Cancellation Exposure
* **Overall Marketplace Cancellation Rate:** **2.40%** across all 100,000 orders, with an average freight-to-GMV ratio of **19.97%**.
* **Highest-Cancellation Categories:** `watches_gifts` (**2.80%** cancellation rate, `19.89%` freight ratio), `cool_stuff` (**2.70%**), `housewares` (**2.54%**), and `furniture_decor` (**2.51%**).

## 3. Operational Recommendations
1. **Enforce Seller SLA Probation & Dispatch Alerts:** Because **443 sellers (14.3%)** generate **91.86% of all late deliveries**, introducing automated 24-hour dispatch warnings and search-ranking penalties for chronic late shippers can recover customer review scores from **1.52** back toward the **4.76** on-time benchmark.
2. **Audit High-Cancellation Categories:** Conduct packaging, carrier-handoff, and listing-accuracy reviews on `watches_gifts` (`2.80%`) and `cool_stuff` (`2.70%`) to reduce pre-delivery cancellations.
3. **Regional Carrier Routing Optimization:** Benchmark carrier transit times in categories exceeding the **20.0%** freight-to-GMV threshold (`housewares` at `20.02%`) to protect buyer checkout conversion.
