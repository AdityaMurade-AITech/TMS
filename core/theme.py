import streamlit as st
BRAND={"name":"Transport Khata","tagline":"Zero Spam•Zero Wallet Lock-in"}
def apply_theme():
    st.markdown(
        """
        <style>
        /* 1. मोबाइल व डेस्कटॉप ब्राउझरला फक्त Light Mode वापरण्यास भाग पाडणे */
        :root, html, body {
            color-scheme: light !important;
            background-color: #F5F7FB !important;
            color: #172033 !important;
        }

        [data-testid="stAppViewContainer"], [data-testid="stMain"] {
            background-color: #F5F7FB !important;
            color: #172033 !important;
        }

        /* 2. सर्व Input Boxes (Text, Number, Date) पांढरे करणे */
        input, textarea, select,
        [data-testid="stTextInput"] input,
        [data-testid="stNumberInput"] input,
        [data-testid="stDateInput"] input,
        [data-baseweb="input"] > div,
        [data-baseweb="base-input"] {
            background-color: #FFFFFF !important;
            color: #172033 !important;
            -webkit-text-fill-color: #172033 !important;
            border: 1px solid #DCE3ED !important;
            border-radius: 10px !important;
            color-scheme: light !important;
        }

        /* 3. Language आणि इतर Dropdowns (काळा/जांभळा पॉपअप बंद करणे) */
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            color: #172033 !important;
            border: 1px solid #DCE3ED !important;
            border-radius: 10px !important;
        }

        [data-testid="stSelectbox"] [data-baseweb="select"] span,
        [data-testid="stSelectbox"] [data-baseweb="select"] div,
        [data-testid="stSelectbox"] svg {
            color: #172033 !important;
            fill: #172033 !important;
        }

        /* उघडणारा Dropdown Menu (Popover) पांढरा ठेवणे */
        [data-baseweb="popover"],
        [data-baseweb="popover"] > div,
        [data-baseweb="menu"],
        ul[role="listbox"] {
            background-color: #FFFFFF !important;
            color: #172033 !important;
            border: 1px solid #DCE3ED !important;
            border-radius: 10px !important;
        }

        ul[role="listbox"] li,
        [role="option"] {
            background-color: #FFFFFF !important;
            color: #172033 !important;
        }

        /* सिलेक्ट केलेल्या किंवा बोट ठेवलेल्या पर्यायाचा रंग (जांभळा काढून हलका निळा) */
        ul[role="listbox"] li:hover,
        [role="option"]:hover,
        ul[role="listbox"] li[aria-selected="true"],
        [role="option"][aria-selected="true"] {
            background-color: #EFF6FF !important;
            color: #2563EB !important;
            font-weight: 600 !important;
        }

        /* 4. तारीख (Date Picker / Calendar Popup) पूर्णपणे पांढरे ठेवणे */
        [data-baseweb="calendar"],
        [data-baseweb="calendar"] div,
        [data-baseweb="calendar"] header,
        [data-baseweb="datepicker"] {
            background-color: #FFFFFF !important;
            color: #172033 !important;
        }

        [data-baseweb="calendar"] button,
        [data-baseweb="calendar"] select {
            background-color: #FFFFFF !important;
            color: #172033 !important;
        }

        /* निवडलेली तारीख निळ्या रंगात स्पष्ट दिसेल */
        [data-baseweb="calendar"] [aria-selected="true"] {
            background-color: #2563EB !important;
            color: #FFFFFF !important;
            border-radius: 8px !important;
        }

        /* 5. लेबल्स आणि बटणे */
        label, [data-testid="stWidgetLabel"] p {
            color: #172033 !important;
            font-weight: 600 !important;
        }

        .stButton > button[kind="primary"],
        [data-testid="baseButton-primary"] {
            background-color: #2563EB !important;
            color: #FFFFFF !important;
            border-radius: 10px !important;
            border: none !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
