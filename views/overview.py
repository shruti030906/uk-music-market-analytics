import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from src.metrics import calculate_aci, calculate_ds, calculate_cr, calculate_ecs, calculate_sar

def render(df, exploded_df):
    st.header("Executive Dashboard & Market Overview")
    
    if len(df) == 0:
        st.warning("No data available for the selected filters.")
        return
        
    total_entries = len(exploded_df)
    unique_artists = exploded_df['individual_artist'].nunique()
    aci = calculate_aci(exploded_df, total_entries)
    cr = calculate_cr(df)
    ecs = calculate_ecs(df)
    sar = calculate_sar(df)
    
    avg_duration = df['duration_min'].mean() if 'duration_min' in df.columns else 0.0
    single_share = (df['album_type'] == 'Single').mean()
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Unique Artists", unique_artists)
    col2.metric("Artist Concentration (ACI)", f"{aci:.4f}")
    col3.metric("Collaboration Ratio", f"{cr:.1%}")
    
    col4, col5, col6 = st.columns(3)
    col4.metric("Explicit Share", f"{ecs:.1%}")
    col5.metric("Single Share", f"{single_share:.1%}")
    col6.metric("Avg Duration (min)", f"{avg_duration:.2f}")
    
    st.markdown("---")
    
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.subheader("Rank Distribution by Explicitness")
        if 'date' in df.columns:
            daily_explicit = df.groupby(['date', 'is_explicit']).size().reset_index(name='count')
            daily_explicit['is_explicit'] = daily_explicit['is_explicit'].replace({True: 'Explicit', False: 'Clean'})
            fig = px.area(daily_explicit, x='date', y='count', color='is_explicit',
                          color_discrete_map={'Explicit': '#FF0080', 'Clean': '#00D2FF'},
                          title='Daily Explicit vs Clean Tracks')
            fig.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Time series data not available.")
            
    with col_chart2:
        st.subheader("Format Distribution")
        format_counts = df['album_type'].value_counts().reset_index()
        format_counts.columns = ['album_type', 'count']
        fig2 = px.pie(format_counts, names='album_type', values='count', hole=0.5,
                      color_discrete_sequence=['#7928CA', '#1F6FEB'],
                      title="Single vs. Album Market Share")
        fig2.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig2, use_container_width=True)
