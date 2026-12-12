import streamlit as st

# Application branding metadata
BRAND = {
    "name": "Transport Khata",
    "tagline": "Zero Spam • Zero Wallet Lock-in"
}

def apply_theme_BRAND():
    st.markdown("""
        <style>
        /* 1. Main container and padding for mobile and laptop */
        .block-container {
            padding-top: 1.2rem !important;
            padding-bottom: 2rem !important;
            padding-left: 1rem !important;
            padding-right: 1rem !important;
            max-width: 1100px !important;
            margin: 0 auto !important;
        }

        /* 2. Responsive layout for mobile screens (under 640px) */
        @media (max-width: 640px) {
            div[data-testid="stHorizontalBlock"] {
                display: flex !important;
                flex-wrap: wrap !important;
                gap: 8px !important;
            }
            div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
                flex: 1 1 calc(50% - 8px) !important;
                min-width: calc(50% - 8px) !important;
                width: calc(50% - 8px) !important;
            }
        }

        /* 3. Auto-adjusting 4-Card Grid (4 in a row on laptop, 2x2 on mobile) */
        .kpi-auto-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(145px, 1fr));
            gap: 12px;
            width: 100%;
            margin: 12px 0;
        }

        /* 4. Ensure buttons and text do not break on small screens */
        div.stButton > button {
            white-space: nowrap !important;
            overflow: hidden !important;
            text-overflow: ellipsis !important;
            min-height: 44px !important;
            font-size: clamp(0.85rem, 2.5vw, 1rem) !important;
        }

        /* 5. Auto-scaling font sizes for headers and cards */
        h1 { font-size: clamp(1.3rem, 4vw, 1.8rem) !important; }
        h2 { font-size: clamp(1.1rem, 3.5vw, 1.5rem) !important; }
        h3 { font-size: clamp(1rem, 3vw, 1.25rem) !important; }
        </style>
    """, unsafe_allow_html=True)
