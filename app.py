import streamlit as st
import pandas as pd
import datetime

# Must be first
st.set_page_config(
    page_title="UK Top 50 Market Structure Analysis | Atlantic Records",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

from src.data_loader import load_data
from src.components import apply_custom_css
from views import overview, artist_dominance, collaborations, explicitness, album_structure, track_duration, report_generator

def main():
    apply_custom_css()
    
    # Load data
    df, exploded_df = load_data("data/uk_top50_playlist.csv")
    
    if len(df) == 0:
        st.error("Could not load data. Please ensure 'data/uk_top50_playlist.csv' exists.")
        return

    # Sidebar Controls
    st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/c/cb/Atlantic_Records_logo.svg/200px-Atlantic_Records_logo.svg.png", width=150)
    st.sidebar.title("Filters")
    
    # 1. Date Range Picker
    if 'date' in df.columns:
        min_date = df['date'].min().date()
        max_date = df['date'].max().date()
        date_range = st.sidebar.date_input("Date Range", [min_date, max_date], min_value=min_date, max_value=max_date)
    else:
        date_range = None
        
    # 2. Rank Group Filter
    rank_filter = st.sidebar.selectbox("Rank Group", ["All (1-50)", "Top 10", "Top 20", "Top 30-50"])
    
    # 3. Format Toggle
    format_toggle = st.sidebar.selectbox("Format", ["All", "Single", "Album"])
    
    # 4. Collaboration Toggle
    collab_toggle = st.sidebar.selectbox("Collaboration Type", ["All tracks", "Solo only", "Collaborations only"])
    
    # 5. Artist Multi-Select
    all_artists = sorted(exploded_df['individual_artist'].unique())
    selected_artists = st.sidebar.multiselect("Filter by Artist(s)", options=all_artists, default=[])

    # Apply Filters
    filtered_df = df.copy()
    
    if date_range and len(date_range) == 2:
        start_date, end_date = date_range
        filtered_df = filtered_df[(filtered_df['date'].dt.date >= start_date) & (filtered_df['date'].dt.date <= end_date)]
        
    if rank_filter == "Top 10":
        filtered_df = filtered_df[filtered_df['position'] <= 10]
    elif rank_filter == "Top 20":
        filtered_df = filtered_df[filtered_df['position'] <= 20]
    elif rank_filter == "Top 30-50":
        filtered_df = filtered_df[(filtered_df['position'] >= 30) & (filtered_df['position'] <= 50)]
        
    if format_toggle != "All":
        filtered_df = filtered_df[filtered_df['album_type'] == format_toggle]
        
    if collab_toggle == "Solo only":
        filtered_df = filtered_df[~filtered_df['is_collaboration']]
    elif collab_toggle == "Collaborations only":
        filtered_df = filtered_df[filtered_df['is_collaboration']]
        
    if selected_artists:
        # If an artist is selected, keep songs where artist_list contains the artist
        mask = filtered_df['artist_list'].apply(lambda x: any(artist in x for artist in selected_artists))
        filtered_df = filtered_df[mask]

    # Re-explode filtered data for artist-level calculations
    if len(filtered_df) > 0:
        filtered_exploded = filtered_df.explode('artist_list').rename(columns={'artist_list': 'individual_artist'})
    else:
        filtered_exploded = pd.DataFrame(columns=exploded_df.columns)

    # Tabs Configuration
    tabs = st.tabs([
        "📊 Market Overview", 
        "👑 Artist Dominance", 
        "🤝 Collaborations", 
        "🚨 Explicitness", 
        "💿 Album Structure", 
        "⏱️ Track Duration", 
        "📄 Deliverables"
    ])
    
    with tabs[0]:
        overview.render(filtered_df, filtered_exploded)
    with tabs[1]:
        artist_dominance.render(filtered_df, filtered_exploded)
    with tabs[2]:
        collaborations.render(filtered_df, filtered_exploded)
    with tabs[3]:
        explicitness.render(filtered_df, filtered_exploded)
    with tabs[4]:
        album_structure.render(filtered_df, filtered_exploded)
    with tabs[5]:
        track_duration.render(filtered_df, filtered_exploded)
    with tabs[6]:
        report_generator.render(filtered_df, filtered_exploded)

if __name__ == "__main__":
    main()
