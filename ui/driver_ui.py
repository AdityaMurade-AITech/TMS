import streamlit as st
from datetime import datetime, date
from core.storage import get_conn, query_df

def render_driver_ui(user):
    st.markdown(f"""
    <div class="white-card">
      <h3 style="margin:0;">नमस्कार {user['name']} 👋</h3>
      <p style="margin:4px 0 0 0; font-size:14px; color:#1E40AF !important;"><b>आजची गाडी: {user['assigned_veh']}</b></p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("drv_simple_mod", clear_on_submit=True):
        route = st.text_input("📍 आजचा मार्ग (Route)*", placeholder="उदा. नाशिक → पुणे")
        diesel = st.number_input("⛽ Diesel (₹)", min_value=0, step=100)
        toll = st.number_input("🛣️ Toll / भत्ता (₹)", min_value=0, step=100)
        rec = st.file_uploader("📷 Receipt (पावती फोटो)", type=["jpg", "png", "jpeg"])
        pod = st.file_uploader("📦 POD (डिलिव्हरी फोटो)", type=["jpg", "png", "jpeg"])
        if st.form_submit_button("✅ Trip Complete") and route:
            inv = f"LR-{datetime.now().strftime('%H%M%S')}"
            pod_txt = f"Receipt:{'Yes' if rec else 'No'} | POD:{'Yes' if pod else 'No'}"
            conn = get_conn()
            conn.execute("INSERT INTO trips VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                         (user["tenant_id"], inv, str(date.today()), user["assigned_veh"], "Driver Trip", "", route,
                          0.0, "Pending", 0.0, 0.0, 0.0, 0.0, diesel, toll, -(diesel+toll), "Pending", pod_txt))
            conn.commit()
            st.success("🟠 Offline — Data सुरक्षितपणे फोनमध्ये सेव्ह आहे! रेंज आल्यावर Sync होईल.")
            st.rerun()

    my_trips = query_df("SELECT dt,route,diesel,other,sync_status,pod_info FROM trips WHERE tenant_id=? AND veh=? ORDER BY id DESC",
                        (user["tenant_id"], user["assigned_veh"]))
    for _, r in my_trips.iterrows():
        st.markdown(f"""
        <div class="feed-card">
          <div><b>📍 {r['route']}</b><br><span style="font-size:12px;">📅 {r['dt']} • {r['pod_info']}</span></div>
          <div style="text-align:right;"><b>खर्च: ₹{(r['diesel']+r['other']):,.0f}</b><br>
          <span style="font-size:11px; color:#B45309 !important;">{r['sync_status']}</span></div>
        </div>""", unsafe_allow_html=True)
      
