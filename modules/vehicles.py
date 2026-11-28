import streamlit as st
from datetime import date, timedelta
from core.storage import get_conn, query_df

def render_vehicles(tenant_id):
    with st.form("veh_mod_form", clear_on_submit=True):
        v = st.text_input("🚛 गाडी नंबर*", placeholder="MH-15-AB-1234")
        d1, d2, d3 = st.columns(3)
        ins = d1.date_input("Insurance", date.today() + timedelta(days=180))
        per = d2.date_input("Permit", date.today() + timedelta(days=365))
        puc = d3.date_input("PUC", date.today() + timedelta(days=90))
        if st.form_submit_button("💾 गाडी सेव्ह करा") and v:
            conn = get_conn()
            conn.execute("INSERT OR REPLACE INTO vehicles VALUES (?,?,?,?,?)", (tenant_id, v.upper(), str(ins), str(per), str(puc)))
            conn.commit()
            st.success("✅ गाडी सेव्ह झाली!")
            st.rerun()
    df_v = query_df("SELECT * FROM vehicles WHERE tenant_id=?", (tenant_id,))
    if df_v.empty:
        st.info("अजून गाडी जोडलेली नाही.")
    for _, vr in df_v.iterrows():
        st.markdown(f'<div class="feed-card"><div><b>🚛 {vr["veh"]}</b><br><span style="font-size:11px; color:#1E40AF !important;">Ins: {vr["ins"]} | Per: {vr["per"]} | PUC: {vr["puc"]}</span></div></div>', unsafe_allow_html=True)
      
