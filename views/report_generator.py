import streamlit as st
import datetime
from src.metrics import calculate_aci, calculate_ds, calculate_cr, calculate_ecs, calculate_sar

def generate_research_paper(df, exploded_df):
    total_entries = len(exploded_df)
    aci = calculate_aci(exploded_df, total_entries)
    cr = calculate_cr(df)
    ecs = calculate_ecs(df)
    sar = calculate_sar(df)
    single_share = (df['album_type'] == 'Single').mean()
    
    paper = f"""
# Research Paper: UK Top 50 Playlist Market Structure & Localization Analysis

**Date Generated:** {datetime.datetime.now().strftime("%Y-%m-%d")}

## 1. Introduction
This paper analyzes the market structure, artist dominance, and localization trends of the UK Top 50 Spotify playlist. It provides insights into collaboration networks, content explicitness, and release format strategies to aid industry stakeholders in understanding the current musical landscape.

## 2. Market Structure & Artist Dominance
The Artist Concentration Index (ACI) for the selected period is **{aci:.4f}**, reflecting the level of market share concentration among top artists. A lower ACI indicates high diversity, whereas a higher ACI suggests dominance by a select few.

## 3. Collaboration Networks
The Collaboration Ratio stands at **{cr:.1%}**. This metric highlights the propensity of artists to release joint tracks to maximize reach and cross-pollinate fanbases.

## 4. Content Explicitness & Cultural Localization
The Explicit Content Share (ECS) is **{ecs:.1%}**. This figure is indicative of the UK market's cultural acceptance and preference for mature themes in mainstream music consumption.

## 5. Album vs. Single Release Strategies
The Single Share of the market is **{single_share:.1%}**, and the Single vs. Album Ratio (SAR) is **{sar:.2f}**. These metrics indicate the dominance of specific release formats in capturing top chart positions.

## 6. Conclusion
The data suggests that strategic focus on optimal track duration, high-impact collaborations, and targeted single releases are key drivers for chart success in the UK Top 50.
"""
    return paper.strip()

def generate_exec_summary(df, exploded_df):
    total_entries = len(exploded_df)
    aci = calculate_aci(exploded_df, total_entries)
    ecs = calculate_ecs(df)
    cr = calculate_cr(df)
    
    summary = f"""
# Executive Summary for Government/Industry Bodies (BPI, DCMS)

**Date Generated:** {datetime.datetime.now().strftime("%Y-%m-%d")}

## Overview
This briefing outlines key performance indicators derived from the UK Top 50 Spotify Playlist to inform policy, investment, and strategic planning within the UK music industry.

## Key Findings
- **Market Concentration:** An ACI of **{aci:.4f}** indicates current artist market saturation levels.
- **Content Sensitivity:** **{ecs:.1%}** of top tracks feature explicit content, reflecting current UK listener demographics and cultural trends.
- **Collaboration Dynamics:** A collaboration ratio of **{cr:.1%}** demonstrates the industry's reliance on joint ventures for chart success.

## Strategic Action Items
1. **Support Emerging Artists:** In light of the current ACI, funding initiatives should focus on breaking new talent to diversify the upper echelons of the charts.
2. **Format Adaptation:** Align promotional efforts with listener preferences for track lengths and release formats (Singles vs. Albums).
3. **Cultural Monitoring:** Continue to assess the impact of explicit content penetration in mainstream channels.
"""
    return summary.strip()

def render(df, exploded_df):
    st.header("Deliverables & Report Generator")
    
    if len(df) == 0:
        st.warning("No data available to generate reports.")
        return

    st.markdown("Generate comprehensive reports based on the current data selection.")
    
    col1, col2 = st.columns(2)
    
    research_paper = generate_research_paper(df, exploded_df)
    exec_summary = generate_exec_summary(df, exploded_df)
    
    with col1:
        st.subheader("Research Paper")
        st.markdown(f'<div style="height: 400px; overflow-y: auto; padding: 15px; background-color: #161B22; border-radius: 8px;">{research_paper}</div>', unsafe_allow_html=True)
        st.download_button(
            label="Download Research Paper (.md)",
            data=research_paper,
            file_name="UK_Top_50_Research_Paper.md",
            mime="text/markdown",
            use_container_width=True
        )

    with col2:
        st.subheader("Executive Summary")
        st.markdown(f'<div style="height: 400px; overflow-y: auto; padding: 15px; background-color: #161B22; border-radius: 8px;">{exec_summary}</div>', unsafe_allow_html=True)
        st.download_button(
            label="Download Executive Summary (.md)",
            data=exec_summary,
            file_name="UK_Top_50_Executive_Summary.md",
            mime="text/markdown",
            use_container_width=True
        )
