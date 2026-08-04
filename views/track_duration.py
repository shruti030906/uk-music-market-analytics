import streamlit as st
import plotly.express as px
import plotly.figure_factory as ff
import pandas as pd
import numpy as np

def render(df, exploded_df):
    st.header("Track Duration & Listener Preferences")
    
    if len(df) == 0 or 'duration_min' not in df.columns:
        st.warning("No data available.")
        return

    col1, col2 = st.columns(2)
    
    unique_tracks = df.drop_duplicates(subset=['song', 'artist'])
    
    with col1:
        st.subheader("Duration vs Popularity")
        
        # Determine explicit for hover data
        unique_tracks['Explicit Label'] = unique_tracks['is_explicit'].replace({True: 'Explicit', False: 'Clean'})
        
        fig = px.scatter(unique_tracks, x='duration_min', y='popularity', color='Explicit Label',
                         hover_data=['song', 'artist'], trendline='ols',
                         color_discrete_map={'Explicit': '#FF0080', 'Clean': '#00D2FF'},
                         title="Track Duration (min) vs Popularity")
        fig.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Optimal Duration Sweet Spot")
        # KDE for duration
        hist_data = [unique_tracks['duration_min'].dropna()]
        group_labels = ['Duration']
        
        # using plotly express histogram and add kde
        fig2 = px.histogram(unique_tracks, x="duration_min", nbins=40, marginal="violin",
                            color_discrete_sequence=['#00D2FF'],
                            title="Histogram & KDE of Track Durations")
        fig2.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        
        # Add visual highlighting for 2:30 to 3:15
        fig2.add_vrect(x0=2.5, x1=3.25, fillcolor="white", opacity=0.1, layer="below", line_width=0)
        fig2.add_annotation(x=2.875, y=0.9, yref="paper", showarrow=False, text="Optimal Range<br>(2:30 - 3:15)", font=dict(color="white"))
        
        st.plotly_chart(fig2, use_container_width=True)
