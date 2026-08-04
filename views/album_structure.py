import streamlit as st
import plotly.express as px
from src.components import render_insight_panel

def render(df, exploded_df):
    st.header("Album Structure & Release Strategy Analysis")
    
    if len(df) == 0:
        st.warning("No data available.")
        return

    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Total Tracks vs Popularity")
        if 'total_tracks' in df.columns and 'popularity' in df.columns:
            # Group by album total_tracks to find average popularity
            # Drop duplicates if it's snapshot data to avoid over-weighting
            unique_tracks = df.drop_duplicates(subset=['song', 'artist'])
            
            fig = px.scatter(unique_tracks, x='total_tracks', y='popularity', 
                             color='album_type', hover_data=['song', 'artist'],
                             color_discrete_map={'Single': '#1F6FEB', 'Album': '#7928CA'},
                             title="Album Size vs Average Track Popularity")
            fig.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Required metrics missing.")

    with col2:
        st.subheader("Track Length Distribution (Single vs Album)")
        if 'duration_min' in df.columns:
            fig2 = px.histogram(df.drop_duplicates(subset=['song', 'artist']), x='duration_min', color='album_type', 
                                barmode='overlay', nbins=30, opacity=0.7,
                                color_discrete_map={'Single': '#1F6FEB', 'Album': '#7928CA'},
                                title="Duration Distribution: Singles vs Albums")
            fig2.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("Duration data not available.")

    # Strategic Recommendation
    render_insight_panel(
        "Strategic Recommendation for A&R", 
        "For the UK market, assess the performance difference between standalone singles and full-length album tracks. A higher average popularity in shorter, single-release formats suggests focusing on high-frequency, smaller drops (EPs/Singles) to maximize chart visibility."
    )
