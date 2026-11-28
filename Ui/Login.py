import streamlit as st
from core.translations import t
from core.auth import get_user_by_mobile

def render_language_screen():
    st.markdown('<div class="white-card"><h3>🌐 भाषा निवडा / Select Language</h3><p style="font-size:13px; color:#475569 !important;">पुढे जाण्यासाठी तुमची भाषा निवडा</p></div>', unsafe_allow_html=True)
    lang = st.selectbox("Language", ["मराठी", "हिंदी", "English"], label_visibility="collapsed")
    if st.button("पुढे जा / Continue ➡️"):
        st.session_state.lang = lang
        st.rerun()

def render_login_screen(lang):
    st.markdown(f"#### {t(lang, 'login_title')}")
    st.caption("डेमो लॉगिन: **9999999999** (Owner) | **8888888888** (Munim) | **7777777777** (Driver) • नवीन नंबर टाकल्यास Agency Setup उघडेल.")

    if not st.session_state.otp_sent:
        with st.form("mob_step"):
            mob = st.text_input(t(lang, "mobile"), max_chars=10, placeholder="9876543210")
            if st.form_submit_button(t(lang, "send_otp")):
                if len(mob.strip()) == 10 and mob.strip().isdigit():
                    st.session_state.pending_mobile = mob.strip()
                    st.session_state.otp_sent = True
                    st.rerun()
                else:
                    st.error("कृपया 10-अंकी अचूक मोबाईल नंबर टाका.")
    else:
        existing = get_user_by_mobile(st.session_state.pending_mobile)
        with st.form("otp_legal_step"):
            st.info(f"📲 OTP पाठवला आहे: **+91 {st.session_state.pending_mobile}**")
            otp = st.text_input(t(lang, "enter_otp"), type="password", max_chars=4, placeholder="1234")
            with st.expander("📜 Terms & Conditions आणि Privacy Policy वाचा (Draft)"):
                st.write("१. तुमचा ट्रान्सपोर्ट आणि आर्थिक डेटा तुमच्या मालकीचा राहील.\n२. ऑफलाईन डेटा सिंकसाठी सुरक्षित एन्क्रिप्शन वापरले जाते.\n३. RTO अलर्ट्स केवळ स्मरणपत्र आहेत.")
            accepted = st.checkbox(t(lang, "terms_chk"), value=bool(existing))
            if st.form_submit_button(t(lang, "verify_btn")):
                if otp != "1234":
                    st.error("❌ चुकीचा OTP! डेमोसाठी 1234 टाका.")
                elif not accepted:
                    st.error("⚠️ पुढे जाण्यासाठी Terms & Privacy स्वीकारणे आवश्यक आहे.")
                else:
                    st.session_state.otp_sent = False
                    if existing:
                        st.session_state.user = existing
                    else:
                        st.session_state.needs_onboarding = True
                    st.rerun()
        if st.button("⬅️ मोबाईल नंबर बदला"):
            st.session_state.otp_sent = False
            st.rerun()
          
