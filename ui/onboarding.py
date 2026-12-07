import streamlit as st
from core.translations import t
from core.auth import register_new_agency

def render_onboarding(lang):
    st.markdown(f"### {t(lang, 'setup_title')}")
    with st.form("onboarding_form"):
        owner_name = st.text_input("तुमचे नाव*", placeholder="आदित्य मुरादे")
        ag_name = st.text_input("ट्रान्सपोर्ट एजन्सीचे नाव*", placeholder="मुरादे ट्रान्सपोर्ट कंपनी")
        fleet_tier = st.selectbox("किती Trucks आहेत?", ["1–3 Trucks", "4–10 Trucks", "11–30 Trucks", "30+ Trucks"])
        if st.form_submit_button("✅ Agency खाते तयार करा") and owner_name and ag_name:
            user = register_new_agency(st.session_state.pending_mobile, owner_name, ag_name, fleet_tier)
            st.session_state.user = user
            st.session_state.needs_onboarding = False
            st.rerun()
