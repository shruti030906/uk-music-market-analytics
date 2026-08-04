import streamlit as st
import pandas as pd
import plotly.express as px
from scipy.stats import mannwhitneyu
from src.components import render_insight_panel

def render(df, exploded_df):
    st.header("Content Explicitness & Localization Analysis")
    
    if len(df) == 0:
        st.warning("No data available.")
        return

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Explicitness by Rank")
        # Rank-by-rank breakdown
        rank_explicit = df.groupby(['position', 'is_explicit']).size().reset_index(name='count')
        rank_explicit['is_explicit'] = rank_explicit['is_explicit'].replace({True: 'Explicit', False: 'Clean'})
        
        fig = px.bar(rank_explicit, x='position', y='count', color='is_explicit',
                     color_discrete_map={'Explicit': '#FF0080', 'Clean': '#00D2FF'},
                     title="Explicit vs Clean Distribution (Pos 1-50)",
                     labels={'position': 'Rank', 'count': 'Frequency'})
        fig.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Cultural Sensitivity & Popularity")
        
        if 'popularity' in df.columns:
            # Box plot
            fig2 = px.box(df, x='is_explicit', y='popularity', color='is_explicit',
                          color_discrete_map={True: '#FF0080', False: '#00D2FF'},
                          title="Popularity Scores: Explicit vs Clean",
                          labels={'is_explicit': 'Is Explicit'})
            fig2.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig2, use_container_width=True)
            
            # Mann-Whitney U test
            explicit_pop = df[df['is_explicit'] == True]['popularity'].dropna()
            clean_pop = df[df['is_explicit'] == False]['popularity'].dropna()
            
            if len(explicit_pop) > 0 and len(clean_pop) > 0:
                stat, p_value = mannwhitneyu(explicit_pop, clean_pop, alternative='two-sided')
                
                st.markdown("### Statistical Significance")
                st.write(f"**Mann-Whitney U statistic:** {stat:.1f}")
                st.write(f"**P-value:** {p_value:.4f}")
                if p_value < 0.05:
                    st.success("There is a statistically significant difference in popularity between explicit and clean tracks.")
                else:
                    st.info("No statistically significant difference found in popularity between explicit and clean tracks.")
            else:
                st.warning("Not enough data points to run statistical test.")
        else:
            st.info("Popularity metric not available.")

    # Insight Panel
    render_insight_panel(
        "UK Market Insight", 
        "The UK market often shows higher tolerance for explicit content in the top charts compared to more conservative global baselines. Observe how heavily explicit tracks penetrate the top 10 positions."
    )
