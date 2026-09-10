<div align="center">

# 🎯 AdVantage: Omnichannel Marketing Attribution & Unit Economics Analytics

**Data-Driven Markov Chain Multi-Touch Attribution, ROAS Diminishing Returns & Star-Schema Data Warehouse**

[![CI Analytics Pipeline](https://github.com/abdussatarkhan/AdVantage-Marketing-Attribution-Analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/abdussatarkhan/AdVantage-Marketing-Attribution-Analytics/actions)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16.0-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Semantic_Model-F2C811?style=flat-square&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-brightgreen.svg?style=flat-square)](https://github.com/abdussatarkhan/AdVantage-Marketing-Attribution-Analytics)

[Executive Summary](#-executive-summary) • [Architecture & Warehouse](#-star-schema-data-warehouse) • [Visual Analytics Suite](#-visual-analytics-suite-light-edition) • [Advanced SQL Queries](#-advanced-sql-analytics-suite) • [Quickstart & Tests](#-quickstart--reproduction)

</div>

<div align="center">

[![Daily Streak](https://img.shields.io/badge/Daily%20Streak-Active%20%F0%9F%94%A5-brightgreen?style=flat-square&logo=github)](https://github.com/abdussatarkhan)
[![Master Portfolio](https://img.shields.io/badge/Portfolio-50%2B%20Enterprise%20Projects-0e75b6?style=flat-square&logo=github)](https://github.com/abdussatarkhan/abdussatarkhan)
[![Author: Abdussatar](https://img.shields.io/badge/Author-Abdussatar-24292e?style=flat-square&logo=github)](https://github.com/abdussatarkhan)

</div>


---

## 📋 Executive Summary

Modern enterprise marketing teams deploy capital across fragmented digital channels: Paid Search (Google Ads), Paid Social (Meta), Video Ads (YouTube), Affiliate networks, and Email lifecycle nurture. Traditional heuristic attribution models (Last-Touch or First-Touch) either starve upper-funnel discovery or over-credit brand search conversions.

**AdVantage** is an enterprise digital marketing attribution data warehouse and algorithmic intelligence platform designed to:
1. **Model Multi-Touch Attribution (MTA)**: Compare First-Touch, Last-Touch, Linear, and Data-Driven Markov Chain Removal Effect attribution to allocate revenue accurately.
2. **Optimize Blended & Marginal ROAS**: Measure Marketing Efficiency Ratio (MER), Customer Acquisition Cost (CAC), and LTV:CAC ratios across paid campaigns.
3. **Capture Diminishing Returns with Hill Curves**: Model media-mix spend saturation frontiers to prevent wasted ad spend past channel capacity limits.
4. **Deconstruct Customer Journey Pathways**: Analyze conversion path lengths, touchpoint sequences, and device conversion efficiencies across Desktop and Native Mobile Apps.

---

## 📊 Visual Analytics Suite (Light Edition)

### 1️⃣ Executive Marketing Command Center
Executive dashboard tracking 3.84x Blended ROAS (exceeding 3.50x benchmark), $41.20 CAC (-12.4% YoY reduction), $19.42M attributed revenue, 12-month spend vs. revenue trajectories, and channel budget distributions.

<p align="center">
  <img src="screenshots/01_marketing_executive_kpi.png" alt="Executive Marketing Attribution KPI Dashboard" width="95%" />
</p>

---

### 2️⃣ Multi-Touch Attribution (MTA) Model Comparison
Revenue credit distribution across 6 core channels comparing First-Touch, Last-Touch, Linear, and Data-Driven Markov Chain MTA, alongside individual channel Markov Removal Effect indexes.

<p align="center">
  <img src="screenshots/02_multi_touch_attribution_comparison.png" alt="Multi-Touch Attribution Model Comparison" width="95%" />
</p>

---

### 3️⃣ Campaign Diminishing Returns & Marginal ROAS Frontier
Media-mix modeling (MMM) Hill saturation curves illustrating incremental revenue yields across spend levels, coupled with current marginal ROAS vs. historical averages per channel.

<p align="center">
  <img src="screenshots/03_campaign_roas_efficiency_frontier.png" alt="Campaign ROAS Efficiency Frontier" width="95%" />
</p>

---

### 4️⃣ Customer Journey Pathways & Touchpoint Sequences
Distribution of touchpoints required prior to conversion (1 to 8+ touches), and the top 6 converting multi-channel sequences mapped by order volume and conversion rate.

<p align="center">
  <img src="screenshots/04_customer_journey_touchpoints.png" alt="Customer Journey Touchpoints and Paths" width="95%" />
</p>

---

## 🗄️ Star Schema Data Warehouse

The AdVantage dimensional model in PostgreSQL 16 processes millions of clickstream impressions, customer conversions, and daily campaign spend telemetry.

```
                    ┌─────────────────────────┐
                    │       dim_date          │
                    └────────────┬────────────┘
                                 │
                                 ▼
┌──────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│     dim_channels     ├──►│    fact_touchpoints     │◄──┤      dim_campaigns      │
└──────────────────────┘   └─────────────┬───────────┘   └─────────────────────────┘
                                         │
       ┌─────────────────────────────────┼─────────────────────────────────┐
       ▼                                 ▼                                 ▼
┌──────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│   dim_ad_creatives   │   │      dim_audiences      │   │       dim_devices       │
└──────────────────────┘   └─────────────────────────┘   └─────────────────────────┘
       ▲                                 ▲
       │                                 │
┌──────┴──────────────────────┐   ┌──────┴──────────────────────┐
│  fact_attribution_weights   │   │    fact_ad_spend_daily      │
└─────────────────────────────┘   └─────────────────────────────┘
```

### Table Dictionary

| Table Name | Type | Granularity | Key Metrics / Attributes |
|---|---|---|---|
| `dim_channels` | Dimension | 1 row per media channel | Channel code, group (Paid/Earned/Owned), funnel stage |
| `dim_campaigns` | Dimension | 1 row per marketing campaign | Campaign ID, objective type, target CPA, target ROAS multiplier |
| `dim_ad_creatives` | Dimension | 1 row per creative variant | Creative format, headline text, call-to-action |
| `dim_audiences` | Dimension | 1 row per targeted audience | Audience code, segment type, reach size |
| `dim_devices` | Dimension | 1 row per device & platform | Device type (Desktop, iOS, Android), OS, browser |
| `dim_date` | Dimension | 1 row per calendar day | Date key, day name, month, quarter, fiscal quarter |
| `fact_touchpoints` | Fact | 1 row per user touchpoint | User cookie ID, session ID, sequence order, CPC, converting flag |
| `fact_conversions` | Fact | 1 row per completed order | Gross/net order value, path length, hours to convert |
| `fact_attribution_weights` | Accumulating Fact | 1 row per touch-conversion pair | First/Last/Linear/Markov credit %, attributed revenue ($) |
| `fact_ad_spend_daily` | Periodic Snapshot | 1 row per campaign per day | Impressions, clicks, gross spend, CPC, CPM |

---

## 💻 Advanced SQL Analytics Suite

### 1. Multi-Touch Attribution Model Credit Comparison
```sql
SELECT 
    c.channel_name,
    c.channel_group,
    ROUND(SUM(aw.first_touch_credit_pct * conv.net_order_value_usd), 2) AS rev_first_touch_usd,
    ROUND(SUM(aw.last_touch_credit_pct * conv.net_order_value_usd), 2) AS rev_last_touch_usd,
    ROUND(SUM(aw.linear_credit_pct * conv.net_order_value_usd), 2) AS rev_linear_usd,
    ROUND(SUM(aw.markov_data_driven_credit_pct * conv.net_order_value_usd), 2) AS rev_markov_data_driven_usd,
    ROUND(SUM(aw.markov_data_driven_credit_pct * conv.net_order_value_usd) - SUM(aw.last_touch_credit_pct * conv.net_order_value_usd), 2) AS markov_vs_last_touch_delta_usd
FROM advantage_dw.fact_attribution_weights aw
JOIN advantage_dw.fact_conversions conv ON aw.conversion_id = conv.conversion_id
JOIN advantage_dw.dim_channels c ON aw.channel_key = c.channel_key
GROUP BY c.channel_name, c.channel_group
ORDER BY rev_markov_data_driven_usd DESC;
```

### 2. Channel True-Up ROAS & Customer Acquisition Cost (CAC)
```sql
WITH channel_spend AS (
    SELECT 
        channel_key,
        SUM(gross_spend_amount_usd) AS total_ad_spend_usd
    FROM advantage_dw.fact_ad_spend_daily
    GROUP BY channel_key
),
channel_revenue AS (
    SELECT 
        aw.channel_key,
        COUNT(DISTINCT aw.conversion_id) AS attributed_orders_count,
        SUM(aw.attributed_revenue_markov_usd) AS total_markov_revenue_usd
    FROM advantage_dw.fact_attribution_weights aw
    GROUP BY aw.channel_key
)
SELECT 
    ch.channel_name,
    ch.funnel_stage,
    ROUND(cs.total_ad_spend_usd, 2) AS ad_spend_usd,
    ROUND(cr.total_markov_revenue_usd, 2) AS markov_revenue_usd,
    ROUND(cr.total_markov_revenue_usd / NULLIF(cs.total_ad_spend_usd, 0), 2) AS markov_roas_multiplier,
    ROUND(cs.total_ad_spend_usd / NULLIF(cr.attributed_orders_count, 0), 2) AS cost_per_acquisition_cac
FROM advantage_dw.dim_channels ch
JOIN channel_spend cs ON ch.channel_key = cs.channel_key
JOIN channel_revenue cr ON ch.channel_key = cr.channel_key
ORDER BY markov_roas_multiplier DESC;
```

---

## 🚀 Quickstart & Reproduction

### 1. Environment Setup
```bash
git clone https://github.com/abdussatarkhan/AdVantage-Marketing-Attribution-Analytics.git
cd AdVantage-Marketing-Attribution-Analytics
pip install -r requirements.txt
```

### 2. Generate Synthetic Touchpoints & Conversion Data
```bash
python scripts/01_generate_synthetic_data.py --journeys 8000 --out data
```

### 3. Generate Visual Analytics Screenshots
```bash
python scripts/02_generate_light_figures.py
```

### 4. Run Automated Test Suite
```bash
pytest tests/ -v
```

---

## 👨‍💻 Author & Connect

**Abdussatar** — AI Engineer & Data Analytics Specialist  
- GitHub: [@abdussatarkhan](https://github.com/abdussatarkhan)  
- LinkedIn: [linkedin.com/in/abdus-satar-5150813b5](https://www.linkedin.com/in/abdus-satar-5150813b5/)  
- Email: [satarabdus692@gmail.com](mailto:satarabdus692@gmail.com)


---

<div align="center">

### 👨‍💻 Maintained by [Abdussatar (@abdussatarkhan)](https://github.com/abdussatarkhan)
Part of the **[Master Enterprise Data Analytics & AI Portfolio](https://github.com/abdussatarkhan/abdussatarkhan)**.

⭐ If you find this repository valuable, consider dropping a star! ⭐

</div>
