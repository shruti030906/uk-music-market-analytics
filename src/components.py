import streamlit as st

def apply_custom_css():
    st.markdown("""
    <style>
        /* Atlantic Records Dark Theme */
        .main { background-color: #0E1117; }
        
        /* Metric Cards */
        [data-testid="stMetricValue"] {
            font-size: 1.8rem;
            color: #00D2FF; /* Electric Blue */
        }
        
        .stMetric {
            background: rgba(33, 38, 45, 0.7); /* Glassmorphic */
            border-radius: 12px;
            padding: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
        }
        
        /* Headers */
        h1, h2, h3 {
            color: #FFFFFF;
            font-family: 'Inter', sans-serif;
            font-weight: 600;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: #161B22;
            border-radius: 8px 8px 0px 0px;
            color: #8B949E;
            padding-top: 10px;
            padding-bottom: 10px;
            border: 1px solid transparent;
        }
        .stTabs [aria-selected="true"] {
            background-color: #1F6FEB !important;
            color: #FFFFFF !important;
            border-top: 2px solid #7928CA; /* Vibrant Violet Accent */
        }
        
        /* Custom Callout Box */
        .uk-insight-panel {
            background: linear-gradient(135deg, rgba(31,111,235,0.2) 0%, rgba(121,40,202,0.2) 100%);
            border-left: 4px solid #00D2FF;
            padding: 15px;
            border-radius: 5px;
            margin-top: 20px;
            margin-bottom: 20px;
        }
    </style>
    """, unsafe_allow_html=True)

def render_insight_panel(title, content):
    st.markdown(f"""
    <div class="uk-insight-panel">
        <h4 style="margin-top: 0; color: #00D2FF;">💡 {title}</h4>
        <p style="margin-bottom: 0;">{content}</p>
    </div>
    """, unsafe_allow_html=True)
