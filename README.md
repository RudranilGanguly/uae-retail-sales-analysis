# UAE Retail Sales Performance Analysis

> **Analyst:** Rudranil Ganguly · [LinkedIn](https://linkedin.com/in/rudranilganguly)  
> **Tools:** Python · SQL · Power BI  
> **Dataset:** 2,500 transactions across UAE retail (2023–2024)

---

## Business Question

> *Which product categories, regions, and customer segments drive the highest revenue and profitability in UAE retail — and what are the key opportunities to improve performance?*

This is the kind of question a UAE retail or e-commerce company (Noon, Majid Al Futtaim, LuLu Group) would ask their data analytics team. This project replicates a real analyst workflow: raw data → cleaning → analysis → business recommendations.

---

## Key Findings

| # | Finding | Business Impact |
|---|---------|----------------|
| 1 | **Electronics drives 38.9% of total revenue** (AED 1.2M of AED 3.2M total) | Prioritise inventory and marketing spend here |
| 2 | **Dubai accounts for 44.2% of all UAE retail revenue** | Regional expansion opportunity in Abu Dhabi (25%) |
| 3 | **Q4 revenue is 57.1% higher than Q1** — strongest seasonal peak | Plan staffing, stock, and campaigns around Oct–Dec |
| 4 | **Sports category has the highest profit margin at 42.2%** | Under-marketed relative to its profitability |
| 5 | **Discounts above 15% reduce profit margin measurably** | Discount strategy needs a ceiling to protect margins |

---

## Project Structure

```
uae-retail-sales-analysis/
│
├── analysis.py                    ← Main Python analysis (run this first)
├── requirements.txt               ← Python libraries needed
│
├── data/
│   ├── uae_retail_sales.csv       ← Dataset (2,500 rows)
│   └── generate_data.py          ← Script that built the dataset
│
├── sql/
│   └── retail_analysis_queries.sql ← 10 SQL queries (PostgreSQL/BigQuery/Snowflake)
│
└── charts/                        ← All 6 output charts (auto-generated)
    ├── 01_revenue_profit_by_category.png
    ├── 02_monthly_revenue_trend.png
    ├── 03_revenue_by_region.png
    ├── 04_segment_channel_heatmap.png
    ├── 05_discount_impact.png
    └── 06_top_subcategories.png
```

---

## Analysis Charts

### 1. Revenue & Profit by Category
![Revenue by Category](charts/01_revenue_profit_by_category.png)

### 2. Monthly Revenue Trend — 2023 vs 2024
![Monthly Trend](charts/02_monthly_revenue_trend.png)

### 3. Regional Performance
![Regional Performance](charts/03_revenue_by_region.png)

### 4. Customer Segment × Channel Heatmap
![Heatmap](charts/04_segment_channel_heatmap.png)

### 5. Discount Impact on Profit Margin
![Discount Impact](charts/05_discount_impact.png)

### 6. Top 12 Sub-Categories by Revenue
![Sub-Categories](charts/06_top_subcategories.png)

---

## SQL Highlights

The `sql/` folder contains 10 production-ready queries covering:

- Business summary KPIs
- Year-over-year monthly trend with `LAG()` window function
- Regional running totals using `ROWS BETWEEN UNBOUNDED PRECEDING`
- Category ranking with `RANK() OVER PARTITION BY`
- Discount tier profitability analysis
- Executive summary single-row KPI card

**Example — YoY Revenue Comparison using window function:**
```sql
SELECT
    year,
    month_name,
    ROUND(SUM(revenue_aed), 0) AS monthly_revenue,
    ROUND(SUM(revenue_aed) - LAG(SUM(revenue_aed))
          OVER (PARTITION BY month ORDER BY year), 0) AS yoy_change_aed
FROM uae_retail_sales
GROUP BY year, month, month_name
ORDER BY year, month;
```

---

## Business Recommendations

Based on the analysis, three actions stand out:

**1. Protect Electronics margin — it is the revenue engine**  
Electronics is 38.9% of revenue but discounting in this category is eating into margins. Recommend capping electronics discounts at 10% and shifting promotional budget to bundling strategies.

**2. Invest in Abu Dhabi expansion**  
Dubai (44.2%) vs Abu Dhabi (25%) — the gap is wider than the population ratio justifies. Abu Dhabi customers show a higher average order value (AED), suggesting strong purchasing power that is currently under-served.

**3. Build a Q4 readiness playbook**  
Q4 generates 57% more revenue than Q1. Operational planning for this spike — inventory, delivery capacity, customer service — should start in August, not October.

---

## How to Run This Project

```bash
# 1. Clone the repository
git clone https://github.com/rudranilganguly/uae-retail-sales-analysis.git
cd uae-retail-sales-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full analysis (generates all 6 charts)
python analysis.py
```

---

## About Me

Data & Analytics Manager at BCG with 6+ years across BCG, KPMG, and Capgemini.  
Specialising in SQL · Power BI (PL-300 certified) · Python · Snowflake · BigQuery  
📍 Relocating to Dubai, UAE

**Connect:** [LinkedIn](https://linkedin.com/in/rudranilganguly)
