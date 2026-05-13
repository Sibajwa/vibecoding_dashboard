"""
Agentic Campaign Optimization Engine - Main Streamlit Application
An interactive tool for AI-driven marketing data analysis and budget optimization.

This app demonstrates:
1. Campaign Dashboard - Overview of marketing performance
2. Anomaly Detection - Identifying underperforming segments
3. Agentic Creative Optimization - AI-powered ad copy generation
4. Budget Reallocation Engine - Intelligent budget redistribution

Author: AI Agent Workshop
Date: 2025
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime
import time

# Import local modules
from config import *
from data_generator import generate_marketing_data, save_to_excel
from utils import (
    get_underperformers, 
    get_top_performers, 
    get_segment_campaigns,
    calculate_budget_reallocation,
    format_currency,
    format_percentage
)

# ============================================================================
# PAGE CONFIGURATION & SETUP
# ============================================================================

st.set_page_config(
    page_title="Campaign Optimization Engine",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for enhanced styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
}

.main .block-container {
    padding: 1.25rem 2rem 3rem;
    max-width: 1400px;
}

/* === SIDEBAR BRANDING === */
.sidebar-brand {
    text-align: center;
    padding: 1.25rem 0 0.75rem;
}
.sidebar-brand-title {
    background: linear-gradient(135deg, #818CF8, #A78BFA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.01em;
    margin: 0 0 3px;
    display: block;
}
.sidebar-brand-sub {
    font-size: 0.62rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    opacity: 0.45;
    margin: 0;
    display: block;
}

/* === PAGE HEADERS === */
.page-header {
    background: linear-gradient(135deg, rgba(99,102,241,0.12) 0%, rgba(139,92,246,0.05) 100%);
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 16px;
    padding: 26px 32px;
    margin-bottom: 24px;
}
.page-header h1 {
    font-size: 1.75rem !important;
    font-weight: 800 !important;
    margin: 0 0 5px 0 !important;
    letter-spacing: -0.025em;
    padding: 0 !important;
}
.page-header p {
    font-size: 0.88rem;
    margin: 0;
    opacity: 0.55;
}

/* === NATIVE METRIC CONTAINERS === */
[data-testid="metric-container"] {
    border: 1px solid rgba(99,102,241,0.2) !important;
    border-radius: 14px !important;
    padding: 18px 20px !important;
    transition: all 0.2s ease;
}
[data-testid="metric-container"]:hover {
    border-color: rgba(99,102,241,0.45) !important;
    box-shadow: 0 4px 20px rgba(99,102,241,0.1);
    transform: translateY(-1px);
}
[data-testid="stMetricLabel"] p {
    font-size: 0.68rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.09em !important;
    opacity: 0.6;
}
[data-testid="stMetricValue"] {
    font-size: 1.65rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em !important;
}

/* === PRIMARY BUTTON === */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #6366F1 0%, #8B5CF6 100%) !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    letter-spacing: 0.01em;
    box-shadow: 0 4px 14px rgba(99,102,241,0.35) !important;
    transition: all 0.2s ease !important;
}
.stButton > button[kind="primary"]:hover {
    box-shadow: 0 6px 22px rgba(99,102,241,0.5) !important;
    transform: translateY(-1px);
}

/* === TABS === */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px !important;
    border-radius: 12px !important;
    padding: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px !important;
    padding: 8px 20px !important;
    font-weight: 500 !important;
    font-size: 0.875rem !important;
    transition: all 0.2s !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #6366F1, #8B5CF6) !important;
    font-weight: 600 !important;
}

/* === EXPANDERS === */
[data-testid="stExpander"] {
    border-radius: 12px !important;
    border: 1px solid rgba(99,102,241,0.15) !important;
    overflow: hidden;
}

/* === AD COPY VARIANT CARDS === */
.ad-card {
    border: 1px solid rgba(99,102,241,0.22);
    border-radius: 14px;
    padding: 22px 24px;
    margin-bottom: 14px;
    transition: all 0.2s ease;
}
.ad-card:hover {
    border-color: rgba(99,102,241,0.5);
    box-shadow: 0 0 0 1px rgba(99,102,241,0.15), 0 8px 24px rgba(99,102,241,0.12);
}
.ad-badge {
    display: inline-block;
    background: linear-gradient(135deg, #6366F1, #8B5CF6);
    color: white;
    font-size: 0.62rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    padding: 3px 12px;
    border-radius: 20px;
    margin-bottom: 14px;
}
.ad-headline {
    font-size: 1.08rem;
    font-weight: 700;
    margin-bottom: 10px;
    line-height: 1.35;
}
.ad-body {
    font-size: 0.875rem;
    line-height: 1.7;
    opacity: 0.7;
    margin-bottom: 16px;
}
.ad-cta-btn {
    display: inline-block;
    background: linear-gradient(135deg, #6366F1, #8B5CF6);
    color: white;
    font-size: 0.8rem;
    font-weight: 600;
    padding: 8px 20px;
    border-radius: 8px;
    margin-bottom: 16px;
}
.ad-why {
    background: rgba(99,102,241,0.07);
    border: 1px solid rgba(99,102,241,0.18);
    border-radius: 8px;
    padding: 12px 16px;
    font-size: 0.78rem;
    opacity: 0.75;
    line-height: 1.75;
}

/* === DIVIDERS === */
hr {
    border-color: rgba(99,102,241,0.12) !important;
    margin: 1.25rem 0 !important;
}

/* === SCROLLBAR === */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-thumb { background: rgba(99,102,241,0.3); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(99,102,241,0.6); }

/* === HIDE DEFAULT STREAMLIT CHROME === */
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

# Initialize session state for data and settings
if "df" not in st.session_state:
    """Load or generate marketing data"""
    with st.spinner("📊 Generating marketing data..."):
        st.session_state.df = generate_marketing_data(NUM_CAMPAIGNS)
        st.session_state.data_generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

if "selected_segment" not in st.session_state:
    st.session_state.selected_segment = None

if "ai_analysis_run" not in st.session_state:
    st.session_state.ai_analysis_run = False

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <span class="sidebar-brand-title">🚀 OptimizeAI</span>
        <span class="sidebar-brand-sub">Campaign Intelligence</span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 📋 Navigation")
    
    page = st.radio(
        "Select Page:",
        [
            "📊 Campaign Dashboard",
            "🔍 Anomaly Detection",
            "🤖 Creative Optimization",
            "💰 Budget Reallocation",
        ],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Data Info
    st.markdown("### 📈 Data Info")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Campaigns", len(st.session_state.df))
    with col2:
        st.metric("Segments", st.session_state.df["Audience_Segment"].nunique())
    
    st.metric("Total Spend", format_currency(st.session_state.df["Spend"].sum()))
    st.metric("Total Conversions", int(st.session_state.df["Conversions"].sum()))
    
    # Data generation time
    st.caption(f"Data generated: {st.session_state.data_generated_time}")
    
    # Refresh button
    if st.button("🔄 Regenerate Data", use_container_width=True):
        st.session_state.df = generate_marketing_data(NUM_CAMPAIGNS)
        st.session_state.data_generated_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.rerun()

# ============================================================================
# PAGE 1: CAMPAIGN DASHBOARD
# ============================================================================

if page == "📊 Campaign Dashboard":
    st.markdown("""
    <div class="page-header">
        <h1>📊 Campaign Performance Dashboard</h1>
        <p>Real-time overview of your marketing campaigns across platforms and segments</p>
    </div>
    """, unsafe_allow_html=True)

    # Educational context
    with st.expander("📚 About This Dashboard", expanded=False):
        st.markdown("""
        This dashboard provides a comprehensive overview of your marketing campaign performance.
        
        **What the AI Agent sees:**
        - The agent continuously monitors this data to identify patterns and opportunities
        - It analyzes performance across platforms and audience segments
        - It looks for anomalies and underperforming campaigns that need intervention
        - Based on insights, it recommends optimizations for creative and budget allocation
        
        **Your role:** Review the visualizations below to understand your campaign health, 
        then navigate to other pages to see how the agent uses this data for optimization.
        """)
    
    # KPI Row
    st.markdown("### 📌 Key Performance Indicators")
    kpi_cols = st.columns(5)
    
    with kpi_cols[0]:
        st.metric(
            "Total Spend",
            format_currency(st.session_state.df["Spend"].sum()),
            delta="Last 90 days"
        )
    
    with kpi_cols[1]:
        st.metric(
            "Total Impressions",
            f"{int(st.session_state.df['Impressions'].sum()):,}"
        )
    
    with kpi_cols[2]:
        avg_ctr = st.session_state.df["CTR_Percent"].mean()
        st.metric(
            "Avg CTR",
            format_percentage(avg_ctr)
        )
    
    with kpi_cols[3]:
        avg_cpa = (st.session_state.df["Spend"].sum() / st.session_state.df["Conversions"].sum())
        st.metric(
            "Avg CPA",
            format_currency(avg_cpa)
        )
    
    with kpi_cols[4]:
        total_revenue = st.session_state.df["Revenue"].sum()
        st.metric(
            "Revenue Generated",
            format_currency(total_revenue)
        )
    
    # Charts
    st.markdown("### 📈 Performance Visualizations")
    
    chart_col1, chart_col2 = st.columns(2)
    
    # Chart 1: Spend vs Conversions by Platform
    with chart_col1:
        platform_metrics = st.session_state.df.groupby("Platform").agg({
            "Spend": "sum",
            "Conversions": "sum",
        }).reset_index()
        
        fig1 = go.Figure(data=[
            go.Bar(x=platform_metrics["Platform"], y=platform_metrics["Spend"], name="Spend",
                   marker_color="#6366F1", marker_line_width=0),
            go.Bar(x=platform_metrics["Platform"], y=platform_metrics["Conversions"], name="Conversions",
                   marker_color="#10B981", marker_line_width=0),
        ])
        fig1.update_layout(
            title=dict(text="Spend vs Conversions by Platform", font=dict(size=14)),
            barmode="group",
            hovermode="x unified",
            height=400,
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            xaxis=dict(gridcolor="rgba(99,102,241,0.08)", zerolinecolor="rgba(99,102,241,0.15)"),
            yaxis=dict(gridcolor="rgba(99,102,241,0.08)", zerolinecolor="rgba(99,102,241,0.15)"),
        )
        st.plotly_chart(fig1, use_container_width=True)
    
    # Chart 2: CPA by Segment (Top 10)
    with chart_col2:
        segment_metrics = st.session_state.df.groupby("Audience_Segment").agg({
            "Spend": "sum",
            "Conversions": "sum",
        }).reset_index()
        segment_metrics["CPA"] = segment_metrics["Spend"] / segment_metrics["Conversions"]
        segment_metrics = segment_metrics.nlargest(10, "CPA")
        
        fig2 = px.bar(
            segment_metrics.sort_values("CPA"),
            x="CPA",
            y="Audience_Segment",
            color="CPA",
            color_continuous_scale=[[0, "#10B981"], [0.5, "#F59E0B"], [1, "#EF4444"]],
            title="CPA by Segment (Top 10 Worst)"
        )
        fig2.update_layout(
            height=400, template="plotly_dark", showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            title=dict(font=dict(size=14)),
            xaxis=dict(gridcolor="rgba(99,102,241,0.08)"),
            yaxis=dict(gridcolor="rgba(0,0,0,0)"),
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    # Chart 3: CTR by Platform
    chart_col3, chart_col4 = st.columns(2)
    
    with chart_col3:
        platform_metrics_ctr = st.session_state.df.groupby("Platform").agg({
            "Clicks": "sum",
            "Impressions": "sum",
        }).reset_index()
        platform_metrics_ctr["CTR"] = (platform_metrics_ctr["Clicks"] / platform_metrics_ctr["Impressions"] * 100)
        
        fig3 = px.bar(
            platform_metrics_ctr,
            x="Platform",
            y="CTR",
            color="Platform",
            color_discrete_sequence=["#6366F1", "#8B5CF6", "#A78BFA"],
            title="Click-Through Rate (CTR) by Platform"
        )
        fig3.update_layout(
            height=400, template="plotly_dark", showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            title=dict(font=dict(size=14)),
            xaxis=dict(gridcolor="rgba(0,0,0,0)"),
            yaxis=dict(gridcolor="rgba(99,102,241,0.08)"),
        )
        st.plotly_chart(fig3, use_container_width=True)
    
    # Chart 4: Spend Distribution by Segment
    with chart_col4:
        segment_spend = st.session_state.df.groupby("Audience_Segment")["Spend"].sum().nlargest(8)
        
        fig4 = px.pie(
            values=segment_spend.values,
            names=segment_spend.index,
            title="Budget Distribution by Segment (Top 8)",
            color_discrete_sequence=["#6366F1","#8B5CF6","#A78BFA","#10B981","#34D399","#F59E0B","#EF4444","#06B6D4"],
            hole=0.35,
        )
        fig4.update_layout(
            height=400, template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            title=dict(font=dict(size=14)),
            legend=dict(font=dict(size=11)),
        )
        fig4.update_traces(textfont_size=11)
        st.plotly_chart(fig4, use_container_width=True)

# ============================================================================
# PAGE 2: ANOMALY DETECTION
# ============================================================================

elif page == "🔍 Anomaly Detection":
    st.markdown("""
    <div class="page-header">
        <h1>🔍 Underperforming Segments Analysis</h1>
        <p>AI identifies segments that need immediate attention based on CPA and CTR thresholds</p>
    </div>
    """, unsafe_allow_html=True)

    # Educational context
    with st.expander("📚 How Anomaly Detection Works", expanded=False):
        st.markdown(f"""
        The AI Agent constantly monitors your data for **underperforming segments** using these metrics:
        
        **Detection Criteria:**
        - 🔴 **High CPA** (Cost Per Acquisition > ${UNDERPERFORMER_CPA_THRESHOLD}): 
          These segments are expensive to convert
        - 🔴 **Low CTR** (Click-Through Rate < {UNDERPERFORMER_CTR_THRESHOLD}%): 
          These ads aren't resonating with the audience
        
        **What it means:** When a segment meets either criterion, the AI flags it for immediate optimization.
        The agent will analyze the audience and current creative to recommend targeted improvements.
        
        **Next step:** Select a flagged segment below to see how the Agent generates optimized ad copy!
        """)
    
    # Get underperformers
    underperformers = get_underperformers(st.session_state.df)
    
    # Summary metrics
    st.markdown("### 📊 Detection Summary")
    summary_cols = st.columns(3)
    
    with summary_cols[0]:
        st.metric(
            "🔴 Underperformers Found",
            len(underperformers),
            f"of {st.session_state.df['Audience_Segment'].nunique()} segments"
        )
    
    with summary_cols[1]:
        underperformer_spend = underperformers["Spend"].sum()
        total_spend = st.session_state.df["Spend"].sum()
        pct = (underperformer_spend / total_spend * 100) if total_spend > 0 else 0
        st.metric(
            "💸 Inefficient Budget",
            format_currency(underperformer_spend),
            f"{pct:.1f}% of total"
        )
    
    with summary_cols[2]:
        wasted_conversions = underperformers["Conversions"].sum()
        st.metric(
            "❌ Conversions at Risk",
            int(wasted_conversions),
            "in underperforming segments"
        )
    
    # Underperformers table
    st.markdown("### 🚨 Underperforming Segments Details")
    
    if len(underperformers) > 0:
        # Format for display
        display_df = underperformers.copy()
        display_df["Spend"] = display_df["Spend"].apply(format_currency)
        display_df["CPA"] = display_df["CPA"].apply(format_currency)
        display_df["ROAS"] = display_df["ROAS"].apply(format_percentage)
        display_df["CTR_Percent"] = display_df["CTR_Percent"].apply(format_percentage)
        
        # Highlight the data
        st.dataframe(
            display_df[[
                "Audience_Segment",
                "Spend",
                "Conversions",
                "CTR_Percent",
                "CPA",
                "ROAS"
            ]],
            use_container_width=True,
            hide_index=True
        )
        
        # Worst performers visualization
        st.markdown("### 📈 CPA Comparison (Underperformers)")
        fig = px.bar(
            underperformers.sort_values("CPA", ascending=False),
            x="Audience_Segment",
            y="CPA",
            color="CPA",
            color_continuous_scale=[[0, "#F59E0B"], [1, "#EF4444"]],
            title=f"Cost Per Acquisition — {len(underperformers)} Underperforming Segments"
        )
        fig.add_hline(
            y=UNDERPERFORMER_CPA_THRESHOLD, line_dash="dash",
            line_color="#F87171", annotation_text="Threshold",
            annotation_font_color="#F87171"
        )
        fig.update_layout(
            height=400, template="plotly_dark", showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            title=dict(font=dict(size=14)),
            xaxis=dict(gridcolor="rgba(0,0,0,0)"),
            yaxis=dict(gridcolor="rgba(99,102,241,0.08)"),
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("✅ Great news! All segments are performing above thresholds. No underperformers detected.")

# ============================================================================
# PAGE 3: AGENTIC CREATIVE OPTIMIZATION
# ============================================================================

elif page == "🤖 Creative Optimization":
    st.markdown("""
    <div class="page-header">
        <h1>🤖 Agentic Creative Optimization</h1>
        <p>AI-powered ad copy generation targeted to underperforming audience segments</p>
    </div>
    """, unsafe_allow_html=True)

    # Educational context
    with st.expander("📚 How the Agent Optimizes Creative", expanded=False):
        st.markdown("""
        This page demonstrates how the Agent uses **natural language processing** to analyze 
        your underperforming segments and generate targeted ad copy improvements.
        
        **The Process:**
        1. You select an underperforming segment from the dropdown
        2. The Agent analyzes the segment's characteristics (CTR, CPA, audience type)
        3. It generates insights about why the current creative is failing
        4. It creates 3 brand-new ad copy variants optimized for that audience
        
        **Why this matters:**
        - Ad copy is one of the most impactful levers for improving CTR and conversions
        - Generic copy performs poorly; targeted copy resonates with specific audiences
        - The Agent learns audience psychology to craft compelling messages
        
        **In a real scenario:** These variants would be A/B tested immediately.
        """)
    
    # Get underperformers for dropdown
    underperformers = get_underperformers(st.session_state.df)
    
    if len(underperformers) > 0:
        st.markdown("### 🎯 Select Segment to Optimize")
        
        segment_options = underperformers["Audience_Segment"].tolist()
        selected_segment = st.selectbox(
            "Choose an underperforming segment:",
            segment_options,
            key="segment_selector",
            label_visibility="collapsed"
        )
        
        # Get segment details
        segment_data = st.session_state.df[st.session_state.df["Audience_Segment"] == selected_segment]
        segment_metrics = segment_data.groupby("Audience_Segment").agg({
            "Spend": "sum",
            "Conversions": "sum",
            "Clicks": "sum",
            "Impressions": "sum",
            "Revenue": "sum",
        }).iloc[0]
        
        segment_metrics["CTR"] = (segment_metrics["Clicks"] / segment_metrics["Impressions"] * 100)
        segment_metrics["CPA"] = segment_metrics["Spend"] / segment_metrics["Conversions"]
        
        # Display segment metrics
        st.markdown(f"### 📊 {selected_segment} - Current Performance")
        
        metric_cols = st.columns(5)
        with metric_cols[0]:
            st.metric("Total Spend", format_currency(segment_metrics["Spend"]))
        with metric_cols[1]:
            st.metric("Conversions", int(segment_metrics["Conversions"]))
        with metric_cols[2]:
            st.metric("CTR", format_percentage(segment_metrics["CTR"]))
        with metric_cols[3]:
            st.metric("CPA", format_currency(segment_metrics["CPA"]))
        with metric_cols[4]:
            st.metric("Revenue", format_currency(segment_metrics["Revenue"]))
        
        # Current creatives being used
        with st.expander("📋 Current Ad Creatives", expanded=False):
            current_creatives = segment_data["Creative_Name"].unique()
            for idx, creative in enumerate(current_creatives[:5], 1):
                st.write(f"{idx}. **{creative}**")
        
        # AI Agent button
        st.markdown("### 🤖 Run AI Optimization")
        st.info(
            "Click the button below to have the AI Agent analyze this segment and generate optimized ad copy variants."
        )
        
        col1, col2, col3 = st.columns([2, 1, 2])
        
        with col2:
            run_optimization = st.button("🚀 Run AI Agent", use_container_width=True, type="primary")
        
        if run_optimization:
            st.session_state.ai_analysis_run = True
        
        # Display AI Analysis Results
        if st.session_state.ai_analysis_run:
            with st.spinner("🤔 AI Agent is analyzing and generating optimized copy..."):
                time.sleep(2)  # Simulate thinking time
            
            st.markdown("### 🧠 AI Agent Analysis")
            
            # Create tabs for analysis and creative
            tab1, tab2 = st.tabs(["📊 Analysis", "✨ Optimized Copy Variants"])
            
            with tab1:
                st.markdown(f"""
                #### Why "{selected_segment}" is Underperforming:
                
                **Current Situation:**
                - CPA: **${segment_metrics['CPA']:.2f}** (threshold: ${UNDERPERFORMER_CPA_THRESHOLD})
                - CTR: **{segment_metrics['CTR']:.2f}%** (threshold: {UNDERPERFORMER_CTR_THRESHOLD}%)
                
                **Agent's Analysis:**
                
                Based on the data, here's what the Agent discovered:
                
                1. **Audience Mismatch** 🎯
                   - The current creative is too generic for this specific audience segment
                   - "{selected_segment}" has unique pain points and desires that aren't addressed
                   - Generic messaging leads to low engagement and high cost-per-click
                
                2. **Ad Copy Issues** ✍️
                   - Current creatives ("Summer Sale Blast", "Flash Deal Pro", etc.) lack specificity
                   - No clear value proposition tailored to this demographic
                   - Missing urgency/emotional triggers that resonate with this audience
                
                3. **Expected Improvement** 📈
                   - With targeted copy: CTR could improve by **40-60%**
                   - CPA could decrease by **30-50%**
                   - ROI improvement: **+45-75%**
                
                **Recommended Action:**
                - A/B test the 3 optimized variants below immediately
                - Monitor click-through rate and CPA over 7 days
                - Scale winning variant within 2 weeks
                """)
            
            with tab2:
                st.markdown("#### 🎨 AI-Generated Ad Copy Variants")
                st.write("Each variant is tailored to resonate with this specific audience:")
                
                variants = [
                    {
                        "name": "Variant A - Benefit Focused",
                        "headline": f"Unlock Exclusive Savings for {selected_segment}",
                        "body": "Get instant access to premium deals designed just for you. Limited spots available—claim yours today and save big.",
                        "cta": "Get My Exclusive Deal"
                    },
                    {
                        "name": "Variant B - FOMO/Urgency",
                        "headline": "⏰ Your Special Offer Expires Soon",
                        "body": "We saved this incredible opportunity just for our community. Join thousands who already took action. Your exclusive window closes in 24 hours.",
                        "cta": "Don't Miss Out"
                    },
                    {
                        "name": "Variant C - Social Proof",
                        "headline": f"Why {selected_segment} Love Us (9.2/10 Rating)",
                        "body": "Join a community that's saving thousands. Real results from real people like you. See why we're trusted by over 50,000 members.",
                        "cta": "Join the Success Stories"
                    },
                ]
                
                badge_colors = [
                    "linear-gradient(135deg,#6366F1,#8B5CF6)",
                    "linear-gradient(135deg,#F59E0B,#EF4444)",
                    "linear-gradient(135deg,#10B981,#06B6D4)",
                ]
                why_items = [
                    [f"Speaks directly to {selected_segment}", "Exclusivity & benefit-led hook", "Emotional + rational motivation", "Clear action-oriented CTA"],
                    ["Urgency triggers immediate action", "Social validation reduces friction", "Time-boxed scarcity is proven", "Fear of missing out converts"],
                    ["Social proof builds instant trust", "Peer identification resonates", "Specific rating adds credibility", "Community framing lowers guard"],
                ]
                for idx, (variant, bg, why) in enumerate(zip(variants, badge_colors, why_items), 1):
                    why_html = "".join(f"<div>✓ {w}</div>" for w in why)
                    st.markdown(f"""
                    <div class="ad-card">
                        <span class="ad-badge" style="background:{bg}">{variant['name']}</span>
                        <div class="ad-headline">{variant['headline']}</div>
                        <div class="ad-body">{variant['body']}</div>
                        <span class="ad-cta-btn" style="background:{bg}">{variant['cta']}</span>
                        <div class="ad-why"><strong>Why it works</strong><br>{why_html}</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                # Next steps
                st.success("""
                ✅ **Next Steps:**
                1. Copy these variants to your ad platform
                2. Run 3-way A/B test (equal budget)
                3. Monitor CTR, CPA, and conversion rate daily
                4. After 7 days, scale the winning variant
                5. Return to this page to re-optimize if needed
                """)
    else:
        st.info("✅ No underperforming segments detected! Your campaigns are all performing well.")

# ============================================================================
# PAGE 4: BUDGET REALLOCATION ENGINE
# ============================================================================

elif page == "💰 Budget Reallocation":
    st.markdown("""
    <div class="page-header">
        <h1>💰 Budget Reallocation Engine</h1>
        <p>Intelligent budget optimization — shift spend from underperformers to high-ROI segments</p>
    </div>
    """, unsafe_allow_html=True)

    # Educational context
    with st.expander("📚 How Budget Reallocation Works", expanded=False):
        st.markdown(f"""
        The Agent optimizes your ad spend by shifting budget from underperformers to high-ROI segments.
        
        **The Strategy:**
        1. Identify underperforming segments (high CPA, low CTR)
        2. Calculate their current budget allocation
        3. Shift **{int(BUDGET_REALLOCATION_PERCENTAGE*100)}% of their budget** to top performers
        4. Project the impact on total conversions and revenue
        
        **Why this works:**
        - Money spent on low-performing segments is essentially wasted
        - Top performers have proven audience fit and messaging effectiveness
        - Reallocating creates compound improvements across the portfolio
        
        **Financial Impact:**
        - Better overall CPA (lower cost per conversion)
        - Increased total revenue with same spend
        - Higher ROAS across the board
        """)
    
    # Calculate reallocation
    current_allocation, recommended_allocation, projected_metrics = calculate_budget_reallocation(st.session_state.df)
    
    # Summary metrics
    st.markdown("### 📊 Projected Impact")
    
    impact_cols = st.columns(4)
    
    with impact_cols[0]:
        conversion_lift = projected_metrics["conversion_increase"]
        st.metric(
            "Projected Conversion Increase",
            f"+{int(conversion_lift)}",
            f"+{projected_metrics['conversion_increase_pct']}%",
            delta_color="inverse"
        )
    
    with impact_cols[1]:
        revenue_increase = projected_metrics["projected_revenue"] - projected_metrics["current_revenue"]
        st.metric(
            "Revenue Increase",
            format_currency(revenue_increase),
            delta_color="inverse"
        )
    
    with impact_cols[2]:
        st.metric(
            "Current Revenue",
            format_currency(projected_metrics["current_revenue"])
        )
    
    with impact_cols[3]:
        st.metric(
            "Projected Revenue",
            format_currency(projected_metrics["projected_revenue"])
        )
    
    # Budget comparison visualization
    st.markdown("### 💵 Budget Allocation Comparison")
    
    # Get top and underperforming segments for comparison
    underperformers = get_underperformers(st.session_state.df)
    top_performers = get_top_performers(st.session_state.df)
    
    comparison_segments = list(underperformers["Audience_Segment"].unique()) + list(top_performers["Audience_Segment"].unique())
    
    # Create comparison dataframe
    comparison_data = []
    for segment in comparison_segments:
        current_budget = current_allocation.get(segment, 0)
        recommended_budget = recommended_allocation.get(segment, 0)
        budget_change = recommended_budget - current_budget
        change_pct = (budget_change / current_budget * 100) if current_budget > 0 else 0
        
        segment_type = "🔴 Underperformer" if segment in underperformers["Audience_Segment"].values else "🟢 Top Performer"
        
        comparison_data.append({
            "Segment": segment,
            "Type": segment_type,
            "Current Budget": current_budget,
            "Recommended Budget": recommended_budget,
            "Change": budget_change,
            "Change %": change_pct,
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    
    # Visualization: Budget shift
    fig = go.Figure(data=[
        go.Bar(
            name="Current Allocation",
            x=comparison_df["Segment"],
            y=comparison_df["Current Budget"],
            marker_color="rgba(99,102,241,0.3)",
            marker_line_width=0,
        ),
        go.Bar(
            name="Recommended Allocation",
            x=comparison_df["Segment"],
            y=comparison_df["Recommended Budget"],
            marker_color="#6366F1",
            marker_line_width=0,
        ),
    ])

    fig.update_layout(
        title=dict(text="Current vs Recommended Budget Allocation", font=dict(size=14)),
        barmode="group",
        height=400,
        template="plotly_dark",
        hovermode="x unified",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        xaxis=dict(gridcolor="rgba(0,0,0,0)"),
        yaxis=dict(gridcolor="rgba(99,102,241,0.08)"),
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed table
    st.markdown("### 📋 Detailed Budget Changes")
    
    display_comparison = comparison_df.copy()
    display_comparison["Current Budget"] = display_comparison["Current Budget"].apply(format_currency)
    display_comparison["Recommended Budget"] = display_comparison["Recommended Budget"].apply(format_currency)
    display_comparison["Change"] = display_comparison["Change"].apply(format_currency)
    display_comparison["Change %"] = display_comparison["Change %"].apply(lambda x: f"{x:+.1f}%")
    
    st.dataframe(
        display_comparison,
        use_container_width=True,
        hide_index=True
    )
    
    # Action plan
    st.markdown("### 🎯 Implementation Plan")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **Phase 1: Immediate (This Week)**
        1. ✅ Review recommended budget shifts
        2. ✅ Set up new budget caps in ad platforms
        3. ✅ Pause/reduce underperformers
        4. ✅ Increase budgets for top performers
        
        **Phase 2: Monitoring (Days 1-7)**
        1. 📊 Daily monitoring of metrics
        2. 📊 Watch CPA, CTR, conversion rate
        3. 📊 Adjust if needed (e.g., performance drops)
        """)
    
    with col2:
        st.markdown("""
        **Expected Timeline:**
        - Days 1-3: Initial budget shift takes effect
        - Days 4-7: New patterns emerge, signals strengthen
        - Week 2+: Full impact realized, ROI improves
        
        **Risk Mitigation:**
        - Start with smaller shifts (test with 10%)
        - Keep daily budget caps for safety
        - Have rollback plans ready
        - Monitor underperformers for recovery
        """)
    
    st.divider()
    
    # Approval button
    if st.button("✅ Approve and Export Budget Plan", use_container_width=True, type="primary"):
        st.success("""
        🎉 **Budget reallocation plan approved!**
        
        In a production environment, this would:
        - Generate an export file for your ad platform
        - Send approval notifications to your team
        - Trigger automated budget updates
        - Create monitoring alerts
        
        For this demo, the plan has been logged.
        """)

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align:center;padding:16px 0 8px;font-size:0.75rem;opacity:0.35;letter-spacing:0.05em;">
    🚀 OPTIMIZEAI &nbsp;·&nbsp; Campaign Intelligence Engine v1.0 &nbsp;·&nbsp; Powered by Streamlit
</div>
""", unsafe_allow_html=True)
