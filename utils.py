"""
Utility Functions Module
Contains helper functions for data processing, analysis, and visualization.
"""

import pandas as pd
import numpy as np
from config import *

def get_underperformers(df, cpa_threshold=UNDERPERFORMER_CPA_THRESHOLD, ctr_threshold=UNDERPERFORMER_CTR_THRESHOLD):
    """
    Identify underperforming segments based on CPA and CTR thresholds.
    
    Args:
        df (pd.DataFrame): Marketing data
        cpa_threshold (float): Maximum CPA for good performance
        ctr_threshold (float): Minimum CTR% for good performance
    
    Returns:
        pd.DataFrame: Underperforming segments with aggregate metrics
    """
    # Aggregate by segment
    segment_metrics = df.groupby("Audience_Segment").agg({
        "Spend": "sum",
        "Impressions": "sum",
        "Clicks": "sum",
        "Conversions": "sum",
        "Revenue": "sum",
    }).reset_index()
    
    # Calculate metrics
    segment_metrics["CTR_Percent"] = (segment_metrics["Clicks"] / segment_metrics["Impressions"] * 100).round(2)
    segment_metrics["CPA"] = (segment_metrics["Spend"] / segment_metrics["Conversions"]).round(2)
    segment_metrics["ROAS"] = (segment_metrics["Revenue"] / segment_metrics["Spend"]).round(2)
    
    # Filter underperformers
    underperformers = segment_metrics[
        (segment_metrics["CPA"] > cpa_threshold) | 
        (segment_metrics["CTR_Percent"] < ctr_threshold)
    ].sort_values("CPA", ascending=False)
    
    return underperformers

def get_top_performers(df, n=TOP_PERFORMERS_TO_RECEIVE):
    """
    Identify top performing segments.
    
    Args:
        df (pd.DataFrame): Marketing data
        n (int): Number of top performers to return
    
    Returns:
        pd.DataFrame: Top performing segments
    """
    segment_metrics = df.groupby("Audience_Segment").agg({
        "Spend": "sum",
        "Conversions": "sum",
        "Revenue": "sum",
        "Clicks": "sum",
        "Impressions": "sum",
    }).reset_index()
    
    segment_metrics["CTR_Percent"] = (segment_metrics["Clicks"] / segment_metrics["Impressions"] * 100).round(2)
    segment_metrics["CPA"] = (segment_metrics["Spend"] / segment_metrics["Conversions"]).round(2)
    segment_metrics["ROAS"] = (segment_metrics["Revenue"] / segment_metrics["Spend"]).round(2)
    
    top_performers = segment_metrics.nsmallest(n, "CPA")
    return top_performers

def get_segment_campaigns(df, segment):
    """
    Get all campaigns for a specific segment.
    
    Args:
        df (pd.DataFrame): Marketing data
        segment (str): Segment name
    
    Returns:
        pd.DataFrame: Campaigns for that segment
    """
    return df[df["Audience_Segment"] == segment].sort_values("Spend", ascending=False)

def calculate_budget_reallocation(df, reallocation_pct=BUDGET_REALLOCATION_PERCENTAGE):
    """
    Calculate recommended budget reallocation from underperformers to top performers.
    
    Args:
        df (pd.DataFrame): Marketing data
        reallocation_pct (float): Percentage to shift (e.g., 0.20 for 20%)
    
    Returns:
        tuple: (current_allocation dict, recommended_allocation dict, projected_metrics dict)
    """
    # Get current state
    segment_metrics = df.groupby("Audience_Segment").agg({
        "Spend": "sum",
        "Conversions": "sum",
    }).reset_index()
    segment_metrics["CPA"] = (segment_metrics["Spend"] / segment_metrics["Conversions"]).round(2)
    
    current_allocation = dict(zip(segment_metrics["Audience_Segment"], segment_metrics["Spend"]))
    
    # Identify segments
    underperformers = get_underperformers(df)
    top_performers = get_top_performers(df)
    
    # Calculate budget to reallocate
    underperformer_names = underperformers["Audience_Segment"].tolist()
    budget_to_shift = sum([current_allocation.get(seg, 0) * reallocation_pct for seg in underperformer_names])
    
    # Create recommended allocation
    recommended_allocation = current_allocation.copy()
    
    # Reduce underperformer budgets
    for seg in underperformer_names:
        if seg in recommended_allocation:
            recommended_allocation[seg] = recommended_allocation[seg] * (1 - reallocation_pct)
    
    # Increase top performer budgets
    top_performer_names = top_performers["Audience_Segment"].tolist()
    budget_per_top_performer = budget_to_shift / len(top_performer_names) if top_performer_names else 0
    
    for seg in top_performer_names:
        if seg in recommended_allocation:
            recommended_allocation[seg] = recommended_allocation[seg] + budget_per_top_performer
    
    # Calculate projected metrics
    current_conversions = df["Conversions"].sum()
    current_spend = df["Spend"].sum()
    
    # Estimate new conversions based on CPA of top performers
    top_performer_avg_cpa = top_performers["CPA"].mean() if len(top_performers) > 0 else current_spend / current_conversions
    projected_conversions = int(current_spend / top_performer_avg_cpa)
    conversion_increase = projected_conversions - current_conversions
    conversion_increase_pct = (conversion_increase / current_conversions * 100) if current_conversions > 0 else 0
    
    projected_metrics = {
        "current_conversions": current_conversions,
        "projected_conversions": projected_conversions,
        "conversion_increase": conversion_increase,
        "conversion_increase_pct": round(conversion_increase_pct, 1),
        "current_revenue": current_conversions * AVERAGE_REVENUE_PER_CONVERSION,
        "projected_revenue": projected_conversions * AVERAGE_REVENUE_PER_CONVERSION,
    }
    
    return current_allocation, recommended_allocation, projected_metrics

def format_currency(value):
    """Format a number as currency."""
    return f"${value:,.2f}"

def format_percentage(value):
    """Format a number as percentage."""
    return f"{value:.1f}%"
