import streamlit as st
import pandas as pd
import plotly.express as px
import networkx as nx
from pyvis.network import Network
import streamlit.components.v1 as components
import os

def render(df, exploded_df):
    st.header("Collaboration Structure & Network Analysis")
    
    if len(df) == 0:
        st.warning("No data available.")
        return
        
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.subheader("Collaboration Metrics")
        
        # Calculate Avg Collaborators
        track_artist_counts = exploded_df.groupby('song')['individual_artist'].nunique()
        avg_collabs = track_artist_counts.mean()
        
        st.metric("Avg Collaborators per Track", f"{avg_collabs:.2f}")
        
        st.subheader("Performance Comparison")
        # Solo vs Collaborative across rank groups (Top 10 vs 11-50)
        df_copy = df.copy()
        df_copy['Rank Group'] = pd.cut(df_copy['position'], bins=[0, 10, 50], labels=['Top 10', '11-50'])
        df_copy['Track Type'] = df_copy['is_collaboration'].map({True: 'Collaborative', False: 'Solo'})
        
        perf_data = df_copy.groupby(['Rank Group', 'Track Type']).size().reset_index(name='Count')
        
        fig = px.bar(perf_data, x='Rank Group', y='Count', color='Track Type', barmode='group',
                     color_discrete_map={'Collaborative': '#00D2FF', 'Solo': '#7928CA'},
                     title="Solo vs Collaborative by Rank Group")
        fig.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig, use_container_width=True)

    with col1:
        st.subheader("Collaboration Network")
        st.markdown("Nodes represent artists. Edges represent shared tracks.")
        
        # Build Network
        # Only consider songs with > 1 artist
        collab_songs = df[df['is_collaboration']]
        
        if len(collab_songs) > 0:
            G = nx.Graph()
            
            # Count artist appearances for node size
            artist_counts = exploded_df['individual_artist'].value_counts().to_dict()
            
            for _, row in collab_songs.iterrows():
                artists = row['artist_list']
                if len(artists) > 1:
                    for i in range(len(artists)):
                        for j in range(i + 1, len(artists)):
                            a1, a2 = artists[i], artists[j]
                            if G.has_edge(a1, a2):
                                G[a1][a2]['weight'] += 1
                            else:
                                G.add_edge(a1, a2, weight=1)
                                
            # Add nodes with size
            for node in G.nodes():
                size = artist_counts.get(node, 1) * 2
                G.nodes[node]['size'] = size
                G.nodes[node]['title'] = f"{node} ({artist_counts.get(node, 1)} appearances)"

            net = Network(height='500px', width='100%', bgcolor='#0E1117', font_color='white')
            net.from_nx(G)
            
            # Use physics for layout
            net.repulsion(node_distance=100, central_gravity=0.2, spring_length=200, spring_strength=0.05, damping=0.09)
            
            # Save and read HTML
            html_path = 'collab_network.html'
            net.save_graph(html_path)
            
            with open(html_path, 'r', encoding='utf-8') as f:
                html_data = f.read()
                
            components.html(html_data, height=500)
            
            # Cleanup
            if os.path.exists(html_path):
                os.remove(html_path)
        else:
            st.info("No collaborations found for the current filters.")
