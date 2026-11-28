import streamlit as st
from core.theme import BRAND, apply_design_system
from core.storage import init_db
from ui.components import render_topbar
from ui.login import render_language_screen, render_login_screen
from ui.onboarding import render_onboarding
from ui.dashboard import render_owner_munim_dashboard
from ui.driver_ui import render_driver_ui

st.set_page_config(page_title=f"{BRAND['name']} — Transport Khata", page_icon="🚛", layout="centered", initial_sidebar_state="collapsed")
apply_design_system()
init_db()

for k, v in [("lang", None), ("otp_sent", False), ("pending_mobile", ""), ("user", None), ("needs_onboarding", False)]:
    if k not in st.session_state:
        st.session_state[k] = v

pend_cnt = render_topbar()

if not st.session_state.lang:
    render_language_screen()
    st.stop()

if not st.session_state.user and not st.session_state.needs_onboarding:
    render_login_screen(st.session_state.lang)
    st.stop()

if st.session_state.needs_onboarding:
    render_onboarding(st.session_state.lang)
    st.stop()

user = st.session_state.user
c1, c2 = st.columns([3, 1])
role_lbl = "👑 मालक" if user["role"] == "Owner" else ("📒 मुनीम" if user["role"] == "Munim" else "🚛 Driver")
c1.markdown(f"**{role_lbl} — {user['name']}**<br><span style='font-size:12px; color:#475569 !important;'>{user['agency_name']} ({user['tenant_id']})</span>", unsafe_allow_html=True)
if c2.button("🚪 बाहेर"):
    st.session_state.user = None
    st.rerun()

if user["role"] == "Driver":
    render_driver_ui(user)
else:
    render_owner_munim_dashboard(user, st.session_state.lang, pend_cnt)
