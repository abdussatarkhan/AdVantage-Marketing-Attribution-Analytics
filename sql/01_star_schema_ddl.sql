-- ============================================================================
-- AdVantage Omnichannel Digital Marketing Attribution Data Warehouse
-- Star Schema DDL (PostgreSQL 16 Enterprise Spec)
-- ============================================================================

CREATE SCHEMA IF NOT EXISTS advantage_dw;
SET search_path TO advantage_dw, public;

-- ----------------------------------------------------------------------------
-- 1. DIMENSION TABLES
-- ----------------------------------------------------------------------------

-- 1.1 Date Dimension
CREATE TABLE IF NOT EXISTS dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    day_name VARCHAR(12) NOT NULL,
    is_weekend BOOLEAN NOT NULL,
    month INT NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name VARCHAR(12) NOT NULL,
    quarter INT NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    year INT NOT NULL,
    fiscal_quarter VARCHAR(8) NOT NULL
);

-- 1.2 Marketing Channels Dimension
CREATE TABLE IF NOT EXISTS dim_channels (
    channel_key SERIAL PRIMARY KEY,
    channel_code VARCHAR(32) NOT NULL UNIQUE, -- e.g., PAID_SEARCH, META_PROSPECTING, YOUTUBE_VIDEO, AFFILIATE
    channel_name VARCHAR(80) NOT NULL,
    channel_group VARCHAR(40) NOT NULL, -- Paid Media, Earned Media, Owned Media
    funnel_stage VARCHAR(30) NOT NULL, -- Top of Funnel (Awareness), Mid (Consideration), Bottom (Conversion)
    attribution_weight_default NUMERIC(4, 2) NOT NULL DEFAULT 1.00
);

-- 1.3 Campaign Master Dimension
CREATE TABLE IF NOT EXISTS dim_campaigns (
    campaign_key BIGSERIAL PRIMARY KEY,
    campaign_id VARCHAR(64) NOT NULL UNIQUE,
    campaign_name VARCHAR(150) NOT NULL,
    channel_key INT NOT NULL REFERENCES dim_channels(channel_key),
    objective_type VARCHAR(40) NOT NULL, -- ROAS Max, Traffic, App Installs, Lead Gen
    target_cpa_usd NUMERIC(10, 2) NOT NULL,
    target_roas_multiplier NUMERIC(6, 2) NOT NULL DEFAULT 3.50,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

-- 1.4 Ad Creatives & Messaging Dimension
CREATE TABLE IF NOT EXISTS dim_ad_creatives (
    creative_key BIGSERIAL PRIMARY KEY,
    creative_id VARCHAR(64) NOT NULL UNIQUE,
    creative_name VARCHAR(150) NOT NULL,
    creative_format VARCHAR(30) NOT NULL, -- Video 15s, Carousel, Static Single Image, Stories 9:16
    headline_text VARCHAR(255),
    call_to_action VARCHAR(40) NOT NULL
);

-- 1.5 Target Audiences & Segments Dimension
CREATE TABLE IF NOT EXISTS dim_audiences (
    audience_key SERIAL PRIMARY KEY,
    audience_code VARCHAR(40) NOT NULL UNIQUE,
    audience_name VARCHAR(100) NOT NULL,
    segment_type VARCHAR(40) NOT NULL, -- First-Party Lookalike, In-Market Intent, Cart Abandoners, Retargeting 30d
    estimated_reach_size BIGINT NOT NULL
);

-- 1.6 Device & Platform Dimension
CREATE TABLE IF NOT EXISTS dim_devices (
    device_key SERIAL PRIMARY KEY,
    device_type VARCHAR(20) NOT NULL, -- Desktop, Mobile Web, iOS Native, Android Native
    os_name VARCHAR(30) NOT NULL,
    browser_name VARCHAR(40) NOT NULL
);

-- ----------------------------------------------------------------------------
-- 2. FACT TABLES
-- ----------------------------------------------------------------------------

-- 2.1 Marketing Touchpoints Fact (Granular Clickstream & Impressions)
CREATE TABLE IF NOT EXISTS fact_touchpoints (
    touchpoint_id BIGSERIAL PRIMARY KEY,
    session_id VARCHAR(64) NOT NULL,
    user_cookie_id VARCHAR(64) NOT NULL,
    date_key INT NOT NULL REFERENCES dim_date(date_key),
    touchpoint_timestamp TIMESTAMP NOT NULL,
    channel_key INT NOT NULL REFERENCES dim_channels(channel_key),
    campaign_key BIGINT NOT NULL REFERENCES dim_campaigns(campaign_key),
    creative_key BIGINT NOT NULL REFERENCES dim_ad_creatives(creative_key),
    device_key INT NOT NULL REFERENCES dim_devices(device_key),
    
    interaction_type VARCHAR(20) NOT NULL, -- Impression, Click, Engagement, Video 75%
    cost_per_click_usd NUMERIC(8, 4) DEFAULT 0.0000,
    touchpoint_sequence_order INT NOT NULL, -- Position in journey (1st, 2nd, etc.)
    is_converting_session BOOLEAN DEFAULT FALSE
);

-- 2.2 Customer Conversions & Orders Fact
CREATE TABLE IF NOT EXISTS fact_conversions (
    conversion_id BIGSERIAL PRIMARY KEY,
    order_id VARCHAR(64) NOT NULL UNIQUE,
    user_cookie_id VARCHAR(64) NOT NULL,
    conversion_date_key INT NOT NULL REFERENCES dim_date(date_key),
    conversion_timestamp TIMESTAMP NOT NULL,
    gross_order_value_usd NUMERIC(12, 2) NOT NULL,
    net_order_value_usd NUMERIC(12, 2) NOT NULL,
    items_purchased_count INT NOT NULL,
    is_first_time_buyer BOOLEAN NOT NULL DEFAULT TRUE,
    journey_touchpoint_count INT NOT NULL,
    journey_time_to_convert_hours NUMERIC(8, 2) NOT NULL
);

-- 2.3 Multi-Touch Attribution Weight Breakdown Fact (Accumulating Snapshot)
CREATE TABLE IF NOT EXISTS fact_attribution_weights (
    attribution_id BIGSERIAL PRIMARY KEY,
    conversion_id BIGINT NOT NULL REFERENCES fact_conversions(conversion_id),
    touchpoint_id BIGINT NOT NULL REFERENCES fact_touchpoints(touchpoint_id),
    channel_key INT NOT NULL REFERENCES dim_channels(channel_key),
    
    first_touch_credit_pct NUMERIC(5, 4) NOT NULL,
    last_touch_credit_pct NUMERIC(5, 4) NOT NULL,
    linear_credit_pct NUMERIC(5, 4) NOT NULL,
    time_decay_credit_pct NUMERIC(5, 4) NOT NULL,
    markov_data_driven_credit_pct NUMERIC(5, 4) NOT NULL,
    
    attributed_revenue_markov_usd NUMERIC(12, 2) NOT NULL,
    attributed_revenue_last_touch_usd NUMERIC(12, 2) NOT NULL
);

-- 2.4 Daily Ad Spend & Traffic Fact
CREATE TABLE IF NOT EXISTS fact_ad_spend_daily (
    spend_id BIGSERIAL PRIMARY KEY,
    date_key INT NOT NULL REFERENCES dim_date(date_key),
    campaign_key BIGINT NOT NULL REFERENCES dim_campaigns(campaign_key),
    channel_key INT NOT NULL REFERENCES dim_channels(channel_key),
    impressions_delivered BIGINT NOT NULL,
    clicks_recorded INT NOT NULL,
    gross_spend_amount_usd NUMERIC(12, 2) NOT NULL,
    cpc_usd NUMERIC(8, 4) GENERATED ALWAYS AS (
        CASE WHEN clicks_recorded > 0 THEN gross_spend_amount_usd / clicks_recorded ELSE 0 END
    ) STORED,
    cpm_usd NUMERIC(8, 4) GENERATED ALWAYS AS (
        CASE WHEN impressions_delivered > 0 THEN (gross_spend_amount_usd / impressions_delivered) * 1000.0 ELSE 0 END
    ) STORED
);

-- ----------------------------------------------------------------------------
-- 3. INDEXES FOR PERFORMANCE
-- ----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_touch_user ON fact_touchpoints(user_cookie_id);
CREATE INDEX IF NOT EXISTS idx_touch_date ON fact_touchpoints(date_key);
CREATE INDEX IF NOT EXISTS idx_conv_user ON fact_conversions(user_cookie_id);
CREATE INDEX IF NOT EXISTS idx_attr_conv ON fact_attribution_weights(conversion_id);
CREATE INDEX IF NOT EXISTS idx_spend_date_camp ON fact_ad_spend_daily(date_key, campaign_key);
