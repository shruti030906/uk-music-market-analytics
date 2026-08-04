import pandas as pd
import streamlit as st
import re

@st.cache_data
def load_data(filepath="data/uk_top50_playlist.csv"):
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        st.error(f"Data file not found at {filepath}")
        return pd.DataFrame(), pd.DataFrame()
    
    # 1. Date
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'])
        
    # 2. Position
    if 'position' in df.columns:
        df['position'] = df['position'].astype(int)
        
    # 3. Clean song
    if 'song' in df.columns:
        df['song'] = df['song'].astype(str).str.strip()
        # handle encoding if necessary (pandas usually handles utf-8 well)

    # 4. Clean artist and explode
    if 'artist' in df.columns:
        df['artist'] = df['artist'].astype(str).str.strip()
        
        def split_artists(artist_str):
            # Regex to split on various delimiters
            # Space-separated "x" or "X", &, ,, ft., feat.
            split_pattern = r'\s*(?:&|,|ft\.|feat\.|\bx\b|\bX\b)\s*'
            artists = re.split(split_pattern, artist_str)
            return [a.strip() for a in artists if a.strip()]

        df['artist_list'] = df['artist'].apply(split_artists)
        df['primary_artist'] = df['artist_list'].apply(lambda x: x[0] if x else "Unknown")
        df['is_collaboration'] = df['artist_list'].apply(lambda x: len(x) > 1)
    else:
        df['artist_list'] = []
        df['primary_artist'] = "Unknown"
        df['is_collaboration'] = False

    # 5. Popularity
    if 'popularity' in df.columns:
        df['popularity'] = pd.to_numeric(df['popularity'], errors='coerce').fillna(0).astype(int)

    # 6. Duration
    if 'duration_ms' in df.columns:
        df['duration_sec'] = df['duration_ms'] / 1000
        df['duration_min'] = df['duration_ms'] / 60000

    # 7. Album Type
    if 'album_type' in df.columns:
        df['album_type'] = df['album_type'].str.capitalize()
        # Ensure only Single or Album
        df.loc[~df['album_type'].isin(['Single', 'Album']), 'album_type'] = 'Album' # Defaulting others

    # 8. Total tracks
    if 'total_tracks' in df.columns:
        df['total_tracks'] = pd.to_numeric(df['total_tracks'], errors='coerce').fillna(1).astype(int)

    # 9. Explicit
    if 'is_explicit' in df.columns:
        df['is_explicit'] = df['is_explicit'].astype(bool)

    # 10. Cover URL
    if 'album_cover_url' in df.columns:
        df['album_cover_url'] = df['album_cover_url'].fillna('https://via.placeholder.com/150?text=No+Cover')

    # Explode
    exploded_df = df.explode('artist_list').rename(columns={'artist_list': 'individual_artist'})

    return df, exploded_df
