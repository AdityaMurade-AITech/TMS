import streamlit as st
from core.storage import query_df, get_conn
from core.translations import t
from core.feature_flags import get_enabled_modules
from modules.alerts import render_doc_alerts
from modules.khata import render_khata_feed, render_udhaar_settlement
from modules.trips import render_trip_entry
from modules.vehicles import render_vehicles
from modules.salary import render_salary_and_gst

def render_owner_munim_dashboard(user, lang, pend_cnt):
    tenant = user["tenant_id"]
    if pend_cnt > 0:
        if st.button(f"🔄 {pend_cnt} नवीन Driver नोंदी Sync करा"):
            conn = get_conn()
            conn.execute("UPDATE trips SET sync_status='Synced' WHERE tenant_id=? AND sync_status='Pending'", (tenant,))
            conn.commit()
            st.rerun()

    render_doc_alerts(tenant)

    df_t = query_df("SELECT * FROM trips WHERE tenant_id=?", (tenant,))
    df_s = query_df("SELECT * FROM salary WHERE tenant_id=?", (tenant,))

    rev = df_t["freight"].sum() if not df_t.empty else 0
    due = df_t["due"].sum() if not df_t.empty else 0
    exp = (df_t["diesel"].sum() + df_t["other"].sum()) if not df_t.empty else 0
    sal = df_s["amt"].sum() if not df_s.empty else 0
    prof = (df_t["profit"].sum() - sal) if not df_t.empty else -sal

    if user["role"] == "Owner":
        p_col = "#059669" if prof >= 0 else "#DC2626"
        st.markdown(f"""
        <div class="white-card">
          <div style="font-size:12px; font-weight:700; color:#475569 !important;">{t(lang, 'net_profit')}</div>
          <div style="font-size:30px; font-weight:800; color:{p_col} !important;">₹ {prof:,.0f}</div>
          <div class="grid2">
            <div class="pill" style="background:#EFF6FF;"><span style="color:#1E40AF !important;">{t(lang, 'freight')}</span><br><b style="font-size:16px; color:#1E40AF !important;">₹ {rev:,.0f}</b></div>
            <div class="pill" style="background:#FFFBEB;"><span style="color:#B45309 !important;">{t(lang, 'udhaar')}</span><br><b style="font-size:16px; color:#B45309 !important;">₹ {due:,.0f}</b></div>
            <div class="pill" style="background:#FEF2F2;"><span style="color:#DC2626 !important;">{t(lang, 'expense')}</span><br><b style="font-size:16px; color:#DC2626 !important;">₹ {exp:,.0f}</b></div>
            <div class="pill" style="background:#ECFDF5;"><span style="color:#059669 !important;">{t(lang, 'salary')}</span><br><b style="font-size:16px; color:#059669 !important;">₹ {sal:,.0f}</b></div>
          </div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="white-card"><b>📒 मुनीम कार्यक्षेत्र</b> • एकूण उधारी: <b>₹{due:,.0f}</b> | एकूण ट्रिप्स: <b>{len(df_t)}</b></div>', unsafe_allow_html=True)

    mods = get_enabled_modules(user["role"], user["fleet_tier"])
    tab_labels = ["🏠 खातेबुक", "➕ ट्रिप", "💰 उधारी", "🚛 गाड्या"]
    if "salary_gst" in mods:
        tab_labels.append("🧾 पगार & GST")

    tabs = st.tabs(tab_labels)
    with tabs[0]:
        render_khata_feed(tenant, user["role"])
    with tabs[1]:
        render_trip_entry(tenant)
    with tabs[2]:
        render_udhaar_settlement(tenant)
    with tabs[3]:
        render_vehicles(tenant)
    if "salary_gst" in mods:
        with tabs[4]:
            render_salary_and_gst(tenant)
