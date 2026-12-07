import streamlit as st

BRAND = {
    "name": "TMS",
    "tagline": "Smart Transport & Profit Khata",
    "logo_path": "assets/tms_logo.png",
    "favicon": "assets/favicon.png",
    "primary": "#1E40AF",
    "navy": "#0F172A"
}

def apply_design_system():
    st.markdown("""
    <style>
    #MainMenu, footer, header, [data-testid="stToolbar"] {visibility: hidden; display: none;}
    .block-container {padding-top: 0.8rem !important; padding-bottom: 3rem !important; max-width: 480px !important;}
    .stApp, [data-testid="stAppViewContainer"] {background-color: #F8FAFC !important; color: #0F172A !important;}
    label, p, span, div, h1, h2, h3, h4, .stMarkdown, [data-testid="stWidgetLabel"] p { color: #0F172A !important; }

    .topbar {
        background: linear-gradient(135deg, #0F172A 0%, #1E40AF 100%) !important;
        padding: 16px 18px; border-radius: 18px; display: flex; justify-content: space-between;
        align-items: center; box-shadow: 0 6px 16px rgba(30, 64, 175, 0.22); margin-bottom: 14px;
    }
    .topbar b, .topbar span {color: #FFFFFF !important;}
    .topbar .sub {color: #BFDBFE !important; font-size: 12px;}
    .badge-ok {background: #065F46 !important; color: #34D399 !important; padding: 4px 10px; border-radius: 20px; font-weight: bold;}
    .badge-pend {background: #92400E !important; color: #FDE68A !important; padding: 4px 10px; border-radius: 20px; font-weight: bold;}

    /* Dropdown आणि Input Styling (काळा बॅकग्राउंड, पांढरा मजकूर) */
    div[data-baseweb="select"] > div, 
    div[data-baseweb="input"] > div, 
    div[data-baseweb="base-input"],
    [data-testid="stFileUploaderDropzone"] {
        background-color: #0F172A !important;
        border-radius: 12px !important;
        color: #FFFFFF !important;
    }
    
    div[data-baseweb="select"] span, 
    div[data-baseweb="select"] div,
    div[data-baseweb="select"] [data-testid="stMarkdownContainer"] p {
        color: #FFFFFF !important;
    }

    ul[data-baseweb="menu"], 
    div[role="listbox"], 
    li[role="option"], 
    div[role="option"] {
        background-color: #0F172A !important;
        color: #FFFFFF !important;
    }

    li[role="option"]:hover, 
    div[role="option"]:hover {
        background-color: #1E40AF !important;
        color: #FFFFFF !important;
    }

    input { color: #FFFFFF !important; -webkit-text-fill-color: #FFFFFF !important; background-color: #0F172A !important; }
    
    button[data-testid="stNumberInputStepDown"], button[data-testid="stNumberInputStepUp"] {
        background-color: #FFFFFF !important; color: #1E40AF !important; border: 1px solid #BFDBFE !important;
        border-radius: 12px !important;
    }
    [data-testid="stFileUploaderDropzone"] button {
        background-color: #FFFFFF !important; color: #1E40AF !important; border: 1px solid #BFDBFE !important;
    }

    .white-card, [data-testid="stForm"] {
        background-color: #FFFFFF !important; padding: 16px !important; border-radius: 16px !important;
        border: 1px solid #E2E8F0 !important; box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04); margin-bottom: 14px;
    }
    .grid2 {display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px;}
    .pill {padding: 12px; border-radius: 12px; font-size: 12px; font-weight: 600;}

    .stButton > button, [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #1E40AF, #2563EB) !important; border-radius: 12px !important;
        border: none !important; padding: 11px 16px !important; width: 100% !important; font-weight: 700; color: #FFFFFF !important;
    }
    .stButton > button p, [data-testid="stFormSubmitButton"] > button p {font-weight: 700; color: #FFFFFF !important;}

    button[data-baseweb="tab"] {background-color: #FFFFFF !important; border-radius: 10px !important; margin-right: 4px;}
    button[data-baseweb="tab"][aria-selected="true"] {border-left: 4px solid #1E40AF !important;}
    button[data-baseweb="tab"] p { color: #0F172A !important; }

    .feed-card {background: #FFFFFF !important; padding: 14px; border-radius: 14px; margin-bottom: 8px; border: 1px solid #E2E8F0;}
    .alert-crit {background: #FEF2F2 !important; border-left: 4px solid #DC2626; padding: 10px 12px; border-radius: 4px;}
    .alert-warn {background: #FFFBEB !important; border-left: 4px solid #D97706; padding: 10px 12px; border-radius: 4px;}
    </style>
    """, unsafe_allow_html=True)
