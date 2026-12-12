import streamlit as st
from core.theme import apply_theme_BRAND
from core.storage import init_db
from ui.components import render_topbar
from ui.login import render_language_screen, render_login_screen
from ui.onboarding import render_onboarding
from ui.dashboard import render_owner_munim_dashboard
from ui.driver_ui import render_driver_ui

st.set_page_config(
    page_title="Transport Khata",
    page_icon="🚛",
    layout="wide",
    initial_sidebar_state="collapsed"
)

apply_theme_BRAND()

# हाय-कॉन्ट्रास्ट बटण आणि स्वच्छ मोबाईल लेआउटसाठी अतिरिक्त UI फिक्स
st.markdown("""
    <style>
    div.stButton > button {
        background-color: #0F4C81 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1rem !important;
        width: 100%;
    }
    div.stButton > button:hover {
        background-color: #1E40AF !important;
        color: #FFFFFF !important;
    }
    </style>
""", unsafe_allow_html=True)

init_db()

# सेशन स्टेट इनिशियलायझेशन (V1 ते V4 साठी स्थिर स्ट्रक्चर)
defaults = [
    ("lang", None),
    ("otp_sent", False),
    ("pending_mobile", ""),
    ("user", None),
    ("needs_onboarding", False),
    ("show_settings", False)
]
for k, v in defaults:
    if k not in st.session_state:
        st.session_state[k] = v

pend_cnt = render_topbar()

if not st.session_state.lang:
    render_language_screen(st.session_state.lang)
    st.stop()

if not st.session_state.user and not st.session_state.needs_onboarding:
    render_login_screen(st.session_state.lang)
    st.stop()

if st.session_state.needs_onboarding:
    render_onboarding(st.session_state.lang)
    st.stop()

user = st.session_state.user
role_lbl = user["role"] if user["role"] in ["Owner", "Munim", "Driver"] else "Driver"
role_marathi = {"Owner": "मालक", "Munim": "मुनीम", "Driver": "ड्रायव्हर"}.get(role_lbl, role_lbl)
agency_name = user.get("agency_name", "")

# सुटसुटीत टॉप प्रोफाईल आणि सेटिंग्ज/मेनू बार
c1, c2, c3 = st.columns([2.5, 1, 1])
with c1:
    st.markdown(f"<div style='font-size:1.05rem; font-weight:700; color:#0F172A;'>👑 {role_marathi} — {user['name']}</div>", unsafe_allow_html=True)
    if agency_name:
        st.caption(agency_name)

with c2:
    if st.button("⚙️ सेटिंग्ज"):
        st.session_state.show_settings = not st.session_state.show_settings

with c3:
    if st.button("🚪 बाहेर"):
        st.session_state.user = None
        st.session_state.show_settings = False
        st.rerun()

# मेनू आणि सेटिंग्ज पॅनेल (भाषा बदलणे आणि ॲप पर्याय)
if st.session_state.show_settings:
    with st.container(border=True):
        st.markdown("#### ⚙️ मेनू आणि सेटिंग्ज")
        s_col1, s_col2 = st.columns(2)
        with s_col1:
            lang_map = {"मराठी": "mr", "हिंदी": "hi", "English": "en"}
            rev_map = {v: k for k, v in lang_map.items()}
            curr_label = rev_map.get(st.session_state.lang, "मराठी")
            selected_lang = st.selectbox("भाषा बदला (Language)", list(lang_map.keys()), index=list(lang_map.keys()).index(curr_label))
            if lang_map[selected_lang] != st.session_state.lang:
                st.session_state.lang = lang_map[selected_lang]
                st.rerun()
        with s_col2:
            st.info(f"📱 मोबाईल: {user.get('phone', 'N/A')} | रोल: {role_marathi}")
        if st.button("✔️ बंद करा"):
            st.session_state.show_settings = False
            st.rerun()

st.divider()

# मुख्य रोल-बेस्ड डॅशबोर्ड
if user["role"] == "Driver":
    render_driver_ui(user)
else:
    render_owner_munim_dashboard(user, st.session_state.lang, pend_cnt)
