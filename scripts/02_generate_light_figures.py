"""
AdVantage Marketing Attribution Analytics - Light Theme Figure Generator
Generates 4 high-resolution, modern light-themed marketing attribution visualizations.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd
import seaborn as sns

# Set global light styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.facecolor'] = '#FFFFFF'
plt.rcParams['axes.facecolor'] = '#FFFFFF'
plt.rcParams['text.color'] = '#0F172A'
plt.rcParams['axes.labelcolor'] = '#334155'
plt.rcParams['xtick.color'] = '#475569'
plt.rcParams['ytick.color'] = '#475569'

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Figure 1: Executive Marketing Attribution & ROAS Hub (Light Theme)
# -------------------------------------------------------------
def generate_fig1_marketing_kpis():
    fig = plt.figure(figsize=(15, 8.5), facecolor='#FAFAFA')
    gs = fig.add_gridspec(3, 3, height_ratios=[0.9, 1.3, 1.3], hspace=0.38, wspace=0.28)
    
    # Header area
    ax_head = fig.add_subplot(gs[0, :])
    ax_head.axis('off')
    
    ax_head.text(0.01, 0.82, "AdVantage Omnichannel Marketing Intelligence & Attribution Hub", 
                 fontsize=19, weight='bold', color='#0F172A')
    ax_head.text(0.01, 0.58, "Multi-Touch Attribution Engine | Blended ROAS, Unit Economics (CAC/LTV) & Ad Spend", 
                 fontsize=11.5, color='#64748B')
    
    # 4 KPI Cards
    kpis = [
        {"title": "BLENDED ROAS", "val": "3.84x", "sub": "+0.42x vs Target Benchmark (3.50x)", "col": "#059669", "alert": "OPTIMAL"},
        {"title": "CUSTOMER ACQUISITION COST", "val": "$41.20", "sub": "-12.4% YoY Efficiency via Markov MTA", "col": "#2563EB", "alert": "EFFICIENT"},
        {"title": "ATTRIBUTED REVENUE", "val": "$19.42M", "sub": "471,000+ Attributed Orders Across 7 Channels", "col": "#0D9488", "alert": "SCALED"},
        {"title": "MARKETING EFFICIENCY RATIO", "val": "26.0%", "sub": "Ad Spend as % of Total Net Revenue", "col": "#7C3AED", "alert": "HEALTHY"}
    ]
    
    for i, k in enumerate(kpis):
        x = 0.01 + i * 0.245
        rect = patches.FancyBboxPatch((x, 0.02), 0.232, 0.44, boxstyle="round,pad=0.015,rounding_size=0.02",
                                      facecolor='#FFFFFF', edgecolor='#E2E8F0', linewidth=1.2)
        ax_head.add_patch(rect)
        ax_head.text(x + 0.015, 0.34, k["title"], fontsize=8.5, weight='bold', color='#64748B')
        ax_head.text(x + 0.015, 0.16, k["val"], fontsize=15, weight='bold', color=k["col"])
        ax_head.text(x + 0.015, 0.06, k["sub"], fontsize=8, color='#475569')
        ax_head.text(x + 0.17, 0.34, k["alert"], fontsize=8, weight='bold', color=k["col"])

    # Chart 1: Spend vs Revenue & Blended ROAS Trend
    ax1 = fig.add_subplot(gs[1, 0:2])
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    spend = [340, 360, 380, 410, 420, 450, 430, 460, 480, 510, 620, 590]  # in $K
    rev = [1220, 1310, 1420, 1560, 1610, 1750, 1680, 1810, 1890, 2010, 2540, 2380] # in $K
    roas = [r / s for r, s in zip(rev, spend)]
    
    ax1.bar(months, rev, label='Attributed Revenue ($K)', color='#DBEAFE', edgecolor='#93C5FD', width=0.55)
    ax1.bar(months, spend, label='Ad Spend ($K)', color='#2563EB', width=0.55)
    
    ax1_twin = ax1.twinx()
    ax1_twin.plot(months, roas, color='#059669', marker='o', linewidth=2.5, label='Blended ROAS (x)')
    ax1_twin.axhline(3.5, color='#F59E0B', linestyle='--', linewidth=1.8, label='Target ROAS (3.5x)')
    ax1_twin.set_ylabel("Blended ROAS (x)", fontsize=10, weight='bold', color='#059669')
    ax1_twin.set_ylim(2.5, 4.8)
    
    ax1.set_title("12-Month Ad Spend vs Attributed Revenue & ROAS Trajectory", fontsize=12, weight='bold', color='#0F172A', pad=10)
    ax1.set_ylabel("Capital ($ Thousands)", fontsize=10, weight='bold')
    ax1.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)

    # Chart 2: Channel Spend Allocation
    ax2 = fig.add_subplot(gs[1, 2])
    channels = ['Paid Search (SEM)', 'Paid Social (Meta)', 'Programmatic Video', 'Affiliate / Influencer', 'Retargeting']
    budget_pct = [38.5, 31.2, 14.8, 9.5, 6.0]
    colors_ch = ['#2563EB', '#0D9488', '#F59E0B', '#7C3AED', '#EC4899']
    
    wedges, texts, autotexts = ax2.pie(budget_pct, labels=channels, autopct='%1.1f%%',
                                       startangle=140, colors=colors_ch,
                                       textprops=dict(color='#0F172A', fontsize=8.5, weight='bold'))
    ax2.set_title("Annual Paid Media Budget Allocation", fontsize=11.5, weight='bold', color='#0F172A', pad=10)

    # Chart 3: CAC by Channel vs Target
    ax3 = fig.add_subplot(gs[2, 0])
    channels_short = ['Paid Search', 'Paid Social', 'Video Ads', 'Affiliate', 'Display']
    cac_vals = [32.4, 44.8, 62.1, 24.5, 51.2]
    ax3.bar(channels_short, cac_vals, color=['#059669', '#2563EB', '#F59E0B', '#10B981', '#64748B'], width=0.55)
    ax3.set_title("Customer Acquisition Cost (CAC) by Channel", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax3.set_ylabel("CAC ($/Customer)", fontsize=9.5, weight='bold')
    ax3.axhline(45.0, color='#DC2626', linestyle=':', linewidth=1.8, label='Max Allowable CAC ($45)')
    ax3.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax3.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8)
    for i, v in enumerate(cac_vals):
        ax3.text(i, v + 1.2, f"${v:.1f}", ha='center', fontsize=9, weight='bold', color='#0F172A')

    # Chart 4: LTV to CAC Ratio by Channel
    ax4 = fig.add_subplot(gs[2, 1])
    ltv_cac = [4.2, 3.4, 2.6, 5.1, 2.8]
    ax4.bar(channels_short, ltv_cac, color='#0D9488', width=0.55, edgecolor='#CBD5E1')
    ax4.set_title("Customer Lifetime Value (LTV) to CAC Ratio", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax4.set_ylabel("LTV : CAC Ratio", fontsize=9.5, weight='bold')
    ax4.axhline(3.0, color='#059669', linestyle='--', linewidth=1.8, label='Healthy Tier (>3.0x)')
    ax4.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax4.legend(loc='upper right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8)
    for i, v in enumerate(ltv_cac):
        ax4.text(i, v + 0.1, f"{v:.1f}x", ha='center', fontsize=9, weight='bold', color='#0F172A')

    # Chart 5: Conversion Rate (%) by Device
    ax5 = fig.add_subplot(gs[2, 2])
    devices = ['Desktop', 'Mobile Web', 'iOS App', 'Android App']
    cvr = [4.12, 2.45, 5.82, 5.34]
    ax5.bar(devices, cvr, color=['#3B82F6', '#60A5FA', '#7C3AED', '#A855F7'], width=0.55)
    ax5.set_title("Funnel Conversion Rate by Platform", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax5.set_ylabel("Conversion Rate (%)", fontsize=9.5, weight='bold')
    ax5.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    for i, v in enumerate(cvr):
        ax5.text(i, v + 0.12, f"{v:.2f}%", ha='center', fontsize=9, weight='bold', color='#0F172A')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "01_marketing_executive_kpi.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 01_marketing_executive_kpi.png")

# -------------------------------------------------------------
# Figure 2: Multi-Touch Attribution Model Comparison (Light Theme)
# -------------------------------------------------------------
def generate_fig2_mta_comparison():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    channels = ['Paid Search', 'Meta Ads', 'YouTube Video', 'Affiliate', 'Email Nurture', 'Organic/Direct']
    first_touch = [28.4, 34.2, 18.5, 6.2, 4.1, 8.6]
    last_touch = [36.5, 20.1, 8.4, 14.8, 12.2, 8.0]
    linear = [31.2, 26.5, 13.8, 10.4, 9.8, 8.3]
    markov_mta = [33.8, 28.4, 15.2, 9.1, 7.5, 6.0]  # Data-driven Markov chain
    
    y = np.arange(len(channels))
    height = 0.2
    
    ax1.barh(y + 1.5*height, first_touch, height, label='First-Touch Attribution', color='#94A3B8')
    ax1.barh(y + 0.5*height, last_touch, height, label='Last-Touch Attribution', color='#F59E0B')
    ax1.barh(y - 0.5*height, linear, height, label='Linear Equal Credit', color='#0D9488')
    ax1.barh(y - 1.5*height, markov_mta, height, label='Data-Driven Markov MTA', color='#2563EB')
    
    ax1.set_yticks(y)
    ax1.set_yticklabels(channels, fontsize=9.5, weight='bold')
    ax1.set_title("Multi-Touch Attribution (MTA) Model Comparison (% Revenue Credit)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_xlabel("Attributed Revenue Credit Share (%)", fontsize=10, weight='bold')
    ax1.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)

    # 2. Markov Chain Removal Effect Chart
    removal_effects = [0.42, 0.36, 0.22, 0.16, 0.14, 0.11]
    ax2.bar(channels, removal_effects, color=['#2563EB', '#3B82F6', '#60A5FA', '#0D9488', '#14B8A6', '#94A3B8'], width=0.55, edgecolor='#CBD5E1')
    ax2.set_xticks(range(len(channels)))
    ax2.set_xticklabels(channels, rotation=22, ha='right', fontsize=8.5, weight='bold')
    ax2.set_title("Markov Chain Removal Effect (Conversion Drop-off When Channel Removed)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_ylabel("Removal Effect Index", fontsize=10, weight='bold')
    ax2.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    for i, v in enumerate(removal_effects):
        ax2.text(i, v + 0.01, f"{v:.2f}", ha='center', fontsize=9, weight='bold', color='#0F172A')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_multi_touch_attribution_comparison.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 02_multi_touch_attribution_comparison.png")

# -------------------------------------------------------------
# Figure 3: Campaign Diminishing Returns & Marginal ROAS (Light Theme)
# -------------------------------------------------------------
def generate_fig3_campaign_efficiency():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    # 1. Hill Saturation Function Diminishing Returns Curve
    spend_range = np.linspace(10, 250, 200) # $K monthly
    # Hill function: R = Rmax * spend^gamma / (K^gamma + spend^gamma)
    rev_search = 1200 * (spend_range**1.4) / (80**1.4 + spend_range**1.4)
    rev_social = 1000 * (spend_range**1.2) / (70**1.2 + spend_range**1.2)
    rev_video = 750 * (spend_range**1.6) / (110**1.6 + spend_range**1.6)
    
    ax1.plot(spend_range, rev_search, color='#2563EB', linewidth=2.5, label='Paid Search Saturation Curve')
    ax1.plot(spend_range, rev_social, color='#0D9488', linewidth=2.5, label='Paid Social Saturation Curve')
    ax1.plot(spend_range, rev_video, color='#F59E0B', linewidth=2.5, label='Video Ads Saturation Curve')
    
    ax1.axvline(120, color='#DC2626', linestyle='--', linewidth=1.5, label='Optimal Portfolio Budget Limit ($120K)')
    ax1.set_title("Marketing Media Mix Modeling (MMM) Hill Saturation Curves", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_xlabel("Monthly Channel Spend ($ Thousands)", fontsize=10, weight='bold')
    ax1.set_ylabel("Incremental Attributed Revenue ($ Thousands)", fontsize=10, weight='bold')
    ax1.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)

    # 2. Marginal ROAS vs Current Spend Point
    channels = ['Paid Search', 'Meta Prospecting', 'Meta Retargeting', 'YouTube Video', 'Affiliate Network']
    marginal_roas = [2.85, 2.15, 4.40, 1.65, 3.90]
    avg_roas = [4.10, 3.20, 5.80, 2.40, 4.60]
    
    x = np.arange(len(channels))
    ax2.bar(x - 0.18, avg_roas, width=0.35, label='Historical Average ROAS', color='#94A3B8')
    ax2.bar(x + 0.18, marginal_roas, width=0.35, label='Current Marginal ROAS ($ Next Dollar)', color='#2563EB')
    ax2.axhline(2.0, color='#DC2626', linestyle=':', linewidth=1.8, label='Breakeven Marginal Threshold (2.0x)')
    ax2.set_xticks(x)
    ax2.set_xticklabels(channels, fontsize=8.5, weight='bold')
    ax2.set_title("Average ROAS vs Marginal ROAS (Next Dollar Capital Efficiency)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_ylabel("Return on Ad Spend (x)", fontsize=10, weight='bold')
    ax2.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax2.legend(loc='upper right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_campaign_roas_efficiency_frontier.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 03_campaign_roas_efficiency_frontier.png")

# -------------------------------------------------------------
# Figure 4: Customer Journey Pathways & Touchpoint Sequences (Light Theme)
# -------------------------------------------------------------
def generate_fig4_conversion_pathways():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    # 1. Path Length Distribution
    path_lengths = [f"{i} Touch" if i == 1 else f"{i} Touches" for i in range(1, 9)]
    order_counts = [14200, 28400, 36200, 24100, 15800, 8900, 4200, 2100]
    
    bars = ax1.bar(path_lengths, order_counts, color='#2563EB', width=0.58, edgecolor='#CBD5E1')
    ax1.set_title("Customer Journey Path Length to Conversion (Touchpoints Count)", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_ylabel("Converted Orders Count", fontsize=10, weight='bold')
    ax1.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    for b in bars:
        ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 500, f"{int(b.get_height()):,}", ha='center', fontsize=8.5, weight='bold', color='#0F172A')

    # 2. Top 6 Multi-Channel Converting Journey Sequences
    paths = [
        'Search → Social → Direct',
        'Social → Video → Search → Direct',
        'Search → Search → Direct',
        'Social → Affiliate → Search',
        'Video → Social → Search',
        'Social → Email → Direct'
    ]
    conversions = [18400, 14200, 12800, 9600, 8100, 6900]
    conv_rates = [4.8, 3.9, 5.4, 3.2, 2.8, 6.1]
    
    bars2 = ax2.barh(paths[::-1], conversions[::-1], color='#0D9488', height=0.55, edgecolor='#CBD5E1')
    ax2.set_title("Top 6 Multi-Channel Converting Touchpoint Paths", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_xlabel("Conversion Volume", fontsize=10, weight='bold')
    ax2.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    for b in bars2:
        ax2.text(b.get_width() + 250, b.get_y() + 0.16, f"{int(b.get_width()):,}", fontsize=9, weight='bold', color='#334155')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_customer_journey_touchpoints.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 04_customer_journey_touchpoints.png")

if __name__ == "__main__":
    generate_fig1_marketing_kpis()
    generate_fig2_mta_comparison()
    generate_fig3_campaign_efficiency()
    generate_fig4_conversion_pathways()
    print("All 4 AdVantage light-themed figures created successfully.")
