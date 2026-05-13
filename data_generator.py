"""
Data Generation Module
Generates realistic marketing campaign data with intentional underperformers.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from config import *

def generate_marketing_data(num_campaigns=NUM_CAMPAIGNS, random_seed=42):
    """
    Generate a realistic marketing dataset with intentional bad performers.
    
    Args:
        num_campaigns (int): Number of campaigns to generate
        random_seed (int): Seed for reproducibility
    
    Returns:
        pd.DataFrame: Marketing data with all calculated metrics
    """
    np.random.seed(random_seed)
    random.seed(random_seed)
    
    data = []
    
    # Identify which segments will be bad performers (intentional)
    bad_segments = ["Tech Bros 25-34", "Soccer Moms 35-45"]
    
    for i in range(num_campaigns):
        campaign_id = f"CAMP_{i+1:04d}"
        platform = random.choice(PLATFORMS)
        segment = random.choice(AUDIENCE_SEGMENTS)
        
        # Create creative names
        creative_names = [
            "Summer Sale Blast",
            "Flash Deal Pro",
            "Limited Time Offer",
            "Exclusive Launch",
            "VIP Access Code",
            "Early Bird Special",
            "Mega Discount Wave",
            "Secret Insider Deal",
        ]
        creative_name = random.choice(creative_names)
        
        # Spending: Most campaigns spend $1k-$10k
        base_spend = np.random.uniform(1000, 10000)
        
        # Impressions: Realistic CPM-based (~$5-10 CPM)
        cpm = np.random.uniform(5, 10)
        impressions = int(base_spend / cpm * 1000)
        
        # CTR: Different for good vs bad segments
        if segment in bad_segments:
            # Bad segments: very low CTR (0.1-0.3%)
            ctr = np.random.uniform(0.001, 0.003)
        else:
            # Good segments: healthy CTR (0.8-2.5%)
            ctr = np.random.uniform(0.008, 0.025)
        
        clicks = int(impressions * ctr)
        
        # Conversion Rate: Different for good vs bad segments
        if segment in bad_segments:
            # Bad segments: very low conversion rate (0.5-2%)
            conversion_rate = np.random.uniform(0.005, 0.02)
        else:
            # Good segments: healthy conversion rate (3-8%)
            conversion_rate = np.random.uniform(0.03, 0.08)
        
        conversions = max(1, int(clicks * conversion_rate))
        
        # Calculate metrics
        ctr_percent = (clicks / impressions * 100) if impressions > 0 else 0
        cpa = base_spend / conversions if conversions > 0 else 0
        revenue = conversions * AVERAGE_REVENUE_PER_CONVERSION
        roas = revenue / base_spend if base_spend > 0 else 0
        
        # Date (random in last 90 days)
        days_ago = random.randint(0, 90)
        date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        
        data.append({
            "Campaign_ID": campaign_id,
            "Date": date,
            "Platform": platform,
            "Audience_Segment": segment,
            "Creative_Name": creative_name,
            "Spend": round(base_spend, 2),
            "Impressions": impressions,
            "Clicks": clicks,
            "Conversions": conversions,
            "CTR_Percent": round(ctr_percent, 2),
            "CPA": round(cpa, 2),
            "ROAS": round(roas, 2),
            "Revenue": round(revenue, 2),
        })
    
    df = pd.DataFrame(data)
    return df

def save_to_excel(df, filename="marketing_data.xlsx"):
    """
    Save the generated data to an Excel file.
    
    Args:
        df (pd.DataFrame): The data to save
        filename (str): Output filename
    """
    try:
        df.to_excel(filename, index=False, sheet_name="Campaign Data")
        print(f"✅ Data exported to {filename}")
    except Exception as e:
        print(f"❌ Error saving to Excel: {e}")

if __name__ == "__main__":
    # Generate data
    print("📊 Generating marketing data...")
    df = generate_marketing_data()
    
    print(f"✅ Generated {len(df)} campaigns")
    print(f"\nData Preview:")
    print(df.head(10))
    
    print(f"\nData Statistics:")
    print(df[["Spend", "Impressions", "Clicks", "Conversions", "CTR_Percent", "CPA", "ROAS"]].describe())
    
    # Save to Excel
    save_to_excel(df)
