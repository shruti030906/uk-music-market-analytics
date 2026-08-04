import pandas as pd
import numpy as np

def calculate_aci(exploded_df, total_playlist_entries):
    """
    Artist Concentration Index (ACI)
    Sum of squared market shares (Herfindahl-Hirschman Index adaptation).
    """
    if total_playlist_entries == 0:
        return 0.0
    artist_counts = exploded_df['individual_artist'].value_counts()
    shares = artist_counts / total_playlist_entries
    aci = (shares ** 2).sum()
    return aci

def calculate_ds(exploded_df, total_playlist_entries):
    """
    Diversity Score (DS)
    Count of Unique Artists / Total Playlist Entries
    """
    if total_playlist_entries == 0:
        return 0.0
    unique_artists = exploded_df['individual_artist'].nunique()
    ds = unique_artists / total_playlist_entries
    return ds

def calculate_cr(df):
    """
    Collaboration Ratio (CR)
    Count of Collaborative Songs / Total Unique Songs
    """
    unique_songs = df.drop_duplicates(subset=['song', 'artist'])
    total_unique_songs = len(unique_songs)
    if total_unique_songs == 0:
        return 0.0
    collaborative_songs = unique_songs['is_collaboration'].sum()
    cr = collaborative_songs / total_unique_songs
    return cr

def calculate_ecs(df):
    """
    Explicit Content Share (ECS)
    Count of Explicit Tracks / Total Tracks in Snapshot
    """
    if len(df) == 0:
        return 0.0
    ecs = df['is_explicit'].mean()
    return ecs

def calculate_sar(df):
    """
    Single vs. Album Ratio (SAR)
    Count of Singles / Count of Albums
    """
    singles = (df['album_type'] == 'Single').sum()
    albums = (df['album_type'] == 'Album').sum()
    if albums == 0:
        return float('inf') if singles > 0 else 0.0
    sar = singles / albums
    return sar

def calculate_cvi(ds, ecs, sar_fraction):
    """
    Content Variety Index (CVI)
    Weighted entropy score combining unique artist density, album type balance, and explicit vs. clean distribution.
    For simplicity, we use:
    CVI = (DS + Balance(Explicit) + Balance(Single vs Album)) / 3
    Balance(x) = 1 - 2*abs(0.5 - x) (where 0.5 is perfectly balanced, giving 1)
    """
    explicit_balance = 1.0 - 2 * abs(0.5 - ecs)
    album_balance = 1.0 - 2 * abs(0.5 - sar_fraction)
    cvi = (ds + explicit_balance + album_balance) / 3.0
    return cvi
