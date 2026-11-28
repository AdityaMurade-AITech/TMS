import streamlit as st
from datetime import date
from core.storage import get_conn, query_df

def render_salary_and_gst(tenant_id):
    with st.form("sal_mod_form", clear_on_submit=True):
        s_name = st.text_input("👷 ड्रायव्हर / कर्मचारी नाव*")
        s_amt = st.number_input("💵 पगार रक्कम (₹)", min_value=0, step=500)
        if st.form_submit_button("💵 पगार नोंदवा") and s_name:
            conn = get_conn()
            conn.execute("INSERT INTO salary VALUES (NULL,?,?,?,?)", (tenant_id, str(date.today()), s_name, s_amt))
            conn.commit()
            st.success("✅ पगार नोंदवला!")
            st.rerun()
    df_t = query_df("SELECT inv,dt,party,gstin,freight,gst_type,gst_amt,total FROM trips WHERE tenant_id=?", (tenant_id,))
    if not df_t.empty:
        st.download_button("📊 GSTR-1 Report डाउनलोड करा (CSV)", df_t.to_csv(index=False).encode("utf-8"), "TMS_GSTR1.csv", "text/csv")
