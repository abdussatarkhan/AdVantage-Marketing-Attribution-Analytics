-- ============================================================================
-- AdVantage Marketing Attribution Analytics - Advanced Analytical SQL Suite
-- ============================================================================

-- Query 1: Multi-Touch Attribution Model Comparison (First vs Last vs Linear vs Markov)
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

-- Query 2: Channel ROAS & CAC True-Up (Ad Spend vs Markov Attributed Revenue)
WITH channel_spend AS (
    SELECT 
        channel_key,
        SUM(gross_spend_amount_usd) AS total_ad_spend_usd,
        SUM(clicks_recorded) AS total_clicks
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
    ROUND(cs.total_ad_spend_usd / NULLIF(cr.attributed_orders_count, 0), 2) AS cost_per_acquisition_cac,
    DENSE_RANK() OVER (ORDER BY (cr.total_markov_revenue_usd / NULLIF(cs.total_ad_spend_usd, 0)) DESC) AS roas_rank
FROM advantage_dw.dim_channels ch
JOIN channel_spend cs ON ch.channel_key = cs.channel_key
JOIN channel_revenue cr ON ch.channel_key = cr.channel_key
ORDER BY markov_roas_multiplier DESC;

-- Query 3: Multi-Channel Customer Journey Sequence Pathway Analysis
WITH journey_paths AS (
    SELECT 
        t.user_cookie_id,
        STRING_AGG(c.channel_name, ' -> ' ORDER BY t.touchpoint_sequence_order) AS path_sequence,
        COUNT(t.touchpoint_id) AS total_touches,
        MAX(CASE WHEN t.is_converting_session THEN 1 ELSE 0 END) AS is_converted
    FROM advantage_dw.fact_touchpoints t
    JOIN advantage_dw.dim_channels c ON t.channel_key = c.channel_key
    GROUP BY t.user_cookie_id
)
SELECT 
    path_sequence,
    COUNT(user_cookie_id) AS journey_instances_count,
    SUM(is_converted) AS total_conversions,
    ROUND((SUM(is_converted)::NUMERIC / COUNT(user_cookie_id)) * 100.0, 2) AS pathway_conversion_rate_pct
FROM journey_paths
GROUP BY path_sequence
HAVING COUNT(user_cookie_id) >= 50
ORDER BY total_conversions DESC
LIMIT 15;

-- Query 4: Daily Marketing Efficiency Ratio (MER) & ROAS Trend
SELECT 
    dt.full_date,
    SUM(s.gross_spend_amount_usd) AS daily_paid_spend,
    ROUND(SUM(s.gross_spend_amount_usd) / NULLIF(SUM(s.clicks_recorded), 0), 4) AS blended_cpc,
    ROUND(AVG(s.gross_spend_amount_usd) OVER (ORDER BY dt.full_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_7d_spend
FROM advantage_dw.fact_ad_spend_daily s
JOIN advantage_dw.dim_date dt ON s.date_key = dt.date_key
GROUP BY dt.full_date
ORDER BY dt.full_date DESC;
