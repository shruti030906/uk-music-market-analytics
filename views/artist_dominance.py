import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

def render(df, exploded_df):
    st.header("Artist Dominance & Concentration")
    
    if len(exploded_df) == 0:
        st.warning("No data available.")
        return

    # Leaderboard
    st.subheader("Top Artists Leaderboard")
    
    artist_stats = exploded_df.groupby('individual_artist').agg(
        total_appearances=('song', 'count'),
        avg_position=('position', 'mean'),
        unique_tracks=('song', 'nunique')
    ).reset_index().sort_values('total_appearances', ascending=False)
    
    # Format for display
    display_df = artist_stats.copy()
    display_df['avg_position'] = display_df['avg_position'].round(1)
    display_df.index = np.arange(1, len(display_df) + 1)
    
    st.dataframe(display_df.head(50), use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Market Concentration (Lorenz Curve)")
        
        # Calculate cumulative market share
        artist_stats_sorted = artist_stats.sort_values('total_appearances', ascending=False).reset_index(drop=True)
        total_appearances = artist_stats_sorted['total_appearances'].sum()
        
        artist_stats_sorted['cumulative_appearances'] = artist_stats_sorted['total_appearances'].cumsum()
        artist_stats_sorted['cumulative_share'] = artist_stats_sorted['cumulative_appearances'] / total_appearances
        artist_stats_sorted['artist_percentile'] = (artist_stats_sorted.index + 1) / len(artist_stats_sorted)
        
        fig = px.line(artist_stats_sorted, x='artist_percentile', y='cumulative_share', 
                      title="Cumulative Artist Market Share",
                      labels={'artist_percentile': 'Fraction of Artists', 'cumulative_share': 'Fraction of Appearances'})
        fig.add_shape(type="line", x0=0, y0=0, x1=1, y1=1, line=dict(color="gray", dash="dash"))
        fig.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        
        # Add markers for Top 5, 10, 20
        top_ns = [5, 10, 20]
        for n in top_ns:
            if len(artist_stats_sorted) >= n:
                x_val = n / len(artist_stats_sorted)
                y_val = artist_stats_sorted.iloc[n-1]['cumulative_share']
                fig.add_annotation(x=x_val, y=y_val, text=f"Top {n}: {y_val:.1%}", showarrow=True, arrowhead=1)
                
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Top 10 Artists Daily Presence")
        if 'date' in exploded_df.columns:
            top_10_artists = artist_stats_sorted.head(10)['individual_artist'].tolist()
            heatmap_data = exploded_df[exploded_df['individual_artist'].isin(top_10_artists)]
            heatmap_counts = heatmap_data.groupby(['date', 'individual_artist']).size().reset_index(name='count')
            
            heatmap_pivot = heatmap_counts.pivot(index='individual_artist', columns='date', values='count').fillna(0)
            
            fig2 = px.imshow(heatmap_pivot, aspect="auto", color_continuous_scale="Purples",
                             title="Daily Appearances of Top 10 Artists")
            fig2.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Time series data not available for heatmap.")
