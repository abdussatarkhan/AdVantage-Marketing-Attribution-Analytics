"""
AdVantage Synthetic Marketing Attribution Data Generator
Generates realistic multi-touch journey sequences, conversions, and ad spend.
"""

import argparse
import datetime
import os
import random
import pandas as pd
import numpy as np

def generate_advantage_dataset(n_journeys=8000, output_dir="data"):
    os.makedirs(output_dir, exist_ok=True)
    random.seed(42)
    np.random.seed(42)
    
    print(f"Generating AdVantage marketing dataset: {n_journeys} user journeys...")
    
    # 1. Channels
    channels = [
        {"id": 1, "name": "Paid Search", "cpc": 2.40, "conv_boost": 0.25},
        {"id": 2, "name": "Meta Ads", "cpc": 1.65, "conv_boost": 0.20},
        {"id": 3, "name": "YouTube Video", "cpc": 0.85, "conv_boost": 0.12},
        {"id": 4, "name": "Affiliate", "cpc": 0.50, "conv_boost": 0.18},
        {"id": 5, "name": "Email Nurture", "cpc": 0.05, "conv_boost": 0.30},
        {"id": 6, "name": "Organic Search", "cpc": 0.00, "conv_boost": 0.22}
    ]
    
    touchpoints = []
    conversions = []
    attributions = []
    
    base_date = datetime.date(2024, 1, 1)
    
    touchpoint_counter = 1
    conversion_counter = 1
    
    for user_idx in range(1, n_journeys + 1):
        user_id = f"USR-{user_idx:07d}"
        path_length = random.choices([1, 2, 3, 4, 5, 6], weights=[0.20, 0.35, 0.25, 0.12, 0.05, 0.03])[0]
        
        user_touches = []
        start_date = base_date + datetime.timedelta(days=random.randint(0, 350))
        
        for step in range(1, path_length + 1):
            ch = random.choice(channels)
            touch_time = datetime.datetime.combine(start_date, datetime.time(random.randint(8, 22), random.randint(0, 59))) + datetime.timedelta(days=step-1)
            
            t_record = {
                "touchpoint_id": touchpoint_counter,
                "user_id": user_id,
                "channel_id": ch["id"],
                "channel_name": ch["name"],
                "sequence_order": step,
                "cpc_usd": ch["cpc"],
                "timestamp": touch_time.strftime("%Y-%m-%d %H:%M:%S")
            }
            touchpoints.append(t_record)
            user_touches.append(t_record)
            touchpoint_counter += 1
            
        # Conversion probability scales with path length and channels
        base_cvr = 0.04 + (0.025 * (path_length - 1))
        is_converted = random.random() < min(base_cvr, 0.65)
        
        if is_converted:
            order_val = round(float(np.clip(np.random.lognormal(4.5, 0.5), 25.0, 650.0)), 2)
            c_record = {
                "conversion_id": conversion_counter,
                "order_id": f"ORD-{conversion_counter:07d}",
                "user_id": user_id,
                "order_value_usd": order_val,
                "path_length": path_length,
                "timestamp": user_touches[-1]["timestamp"]
            }
            conversions.append(c_record)
            
            # Compute Attribution Credits
            for pos, t in enumerate(user_touches):
                # First Touch
                first_cred = 1.0 if pos == 0 else 0.0
                # Last Touch
                last_cred = 1.0 if pos == (path_length - 1) else 0.0
                # Linear
                linear_cred = 1.0 / path_length
                # Markov approximation
                markov_cred = 0.40 if pos in [0, path_length - 1] else 0.20 / max(1, path_length - 2)
                if path_length == 1:
                    markov_cred = 1.0
                elif path_length == 2:
                    markov_cred = 0.5
                    
                attributions.append({
                    "conversion_id": conversion_counter,
                    "touchpoint_id": t["touchpoint_id"],
                    "channel_id": t["channel_id"],
                    "first_touch_credit": first_cred,
                    "last_touch_credit": last_cred,
                    "linear_credit": round(linear_cred, 4),
                    "markov_credit": round(markov_cred, 4),
                    "attributed_rev_markov": round(order_val * markov_cred, 2),
                    "attributed_rev_last_touch": round(order_val * last_cred, 2)
                })
                
            conversion_counter += 1
            
    df_touch = pd.DataFrame(touchpoints)
    df_conv = pd.DataFrame(conversions)
    df_attr = pd.DataFrame(attributions)
    
    df_touch.to_csv(os.path.join(output_dir, "fact_touchpoints.csv"), index=False)
    df_conv.to_csv(os.path.join(output_dir, "fact_conversions.csv"), index=False)
    df_attr.to_csv(os.path.join(output_dir, "fact_attribution_weights.csv"), index=False)
    
    print(f"AdVantage dataset generated in {output_dir}/")
    print(f"  • Touchpoints: {len(df_touch):,}")
    print(f"  • Conversions: {len(df_conv):,}")
    print(f"  • Attributed Revenue: ${df_conv['order_value_usd'].sum():,.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AdVantage Marketing Attribution Data Generator")
    parser.add_argument("--journeys", type=int, default=8000)
    parser.add_argument("--out", type=str, default="data")
    args = parser.parse_args()
    
    generate_advantage_dataset(args.journeys, args.out)
