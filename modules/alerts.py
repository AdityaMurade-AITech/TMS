import streamlit as st
from datetime import datetime, date, timedelta
from core.storage import query_df

def render_doc_alerts(tenant_id):
    df_v = query_df("SELECT * FROM vehicles WHERE tenant_id=?", (tenant_id,))
    if df_v.empty:
        return
    today = date.today()
    warn_limit = today + timedelta(days=30)
    for _, r in df_v.iterrows():
        for col, lbl in [("ins", "Insurance"), ("per", "Permit"), ("puc", "PUC")]:
            try:
                exp = datetime.strptime(r[col], "%Y-%m-%d").date()
                if exp < today:
                    st.markdown(f'<div class="alert-crit">🔴 <b>{r["veh"]}</b>: {lbl} मुदत संपली आहे ({r[col]})!</div>', unsafe_allow_html=True)
                elif exp <= warn_limit:
                    st.markdown(f'<div class="alert-warn">🟠 <b>{r["veh"]}</b>: {lbl} मुदत {r[col]} ला संपत आहे.</div>', unsafe_allow_html=True)
            except:
                pass
