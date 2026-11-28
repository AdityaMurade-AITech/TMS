import streamlit as st
from core.storage import query_df, get_conn

def render_khata_feed(tenant_id, role):
    df_t = query_df("SELECT * FROM trips WHERE tenant_id=? ORDER BY id DESC", (tenant_id,))
    if df_t.empty:
        st.info("अजून कोणतीही ट्रिप नाही. '➕ ट्रिप' वर जाऊन पहिली ट्रिप नोंदवा.")
        return
    for _, r in df_t.iterrows():
        tag_bg, tag_col, tag_txt = ("#FEF3C7", "#B45309", f"बाकी: ₹{r['due']:,.0f}") if r['due'] > 0 else ("#DCFCE7", "#15803D", "जमा पूर्ण")
        right_val = f"₹{r['profit']:,.0f}" if role == "Owner" else f"₹{r['total']:,.0f}"
        st.markdown(f"""
        <div class="feed-card">
          <div><b>{r['party']}</b> • <b style="color:#1E40AF !important;">{r['veh']}</b><br>
          <span style="font-size:12px; color:#475569 !important;">{r['route']} | {r['dt']}</span></div>
          <div style="text-align:right;"><b style="font-size:16px;">{right_val}</b><br>
          <span style="background:{tag_bg}; color:{tag_col} !important; font-size:11px; font-weight:700; padding:2px 8px; border-radius:8px;">{tag_txt}</span></div>
        </div>""", unsafe_allow_html=True)
    st.download_button("📥 CSV Backup डाउनलोड करा", df_t.to_csv(index=False).encode("utf-8"), "TMS_Khata.csv", "text/csv")

def render_udhaar_settlement(tenant_id):
    due_df = query_df("SELECT * FROM trips WHERE tenant_id=? AND due > 0 ORDER BY id DESC", (tenant_id,))
    if due_df.empty:
        st.success("🎉 सर्व देणी पूर्ण आहेत! कोणाकडेही उधारी बाकी नाही.")
        return
    for _, r in due_df.iterrows():
        st.markdown(f'<div class="feed-card"><div><b>{r["inv"]} • {r["party"]}</b><br><span style="font-size:12px;">{r["veh"]} | {r["dt"]}</span></div><b style="color:#B45309 !important;">₹{r["due"]:,.0f}</b></div>', unsafe_allow_html=True)
    with st.form("settle_due_mod"):
        sel = st.selectbox("बिल निवडा", due_df["inv"].tolist())
        amt = st.number_input("जमा रक्कम (₹)", min_value=1, step=500)
        if st.form_submit_button("💵 जमा नोंदवा"):
            row = due_df[due_df["inv"] == sel].iloc[0]
            conn = get_conn()
            conn.execute("UPDATE trips SET paid=?, due=? WHERE inv=? AND tenant_id=?", (row["paid"]+amt, max(0, row["due"]-amt), sel, tenant_id))
            conn.commit()
            st.success("✅ उधारी अपडेट झाली!")
            st.rerun()
