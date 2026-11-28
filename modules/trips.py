import streamlit as st
from datetime import datetime, date
from core.storage import get_conn
from core.calculations import calc_trip_financials

def render_trip_entry(tenant_id):
    with st.form("modular_trip_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        veh = c1.text_input("🚛 गाडी नंबर*", placeholder="MH-15-AB-1234")
        party = c2.text_input("🏢 पार्टी नाव*", placeholder="श्रीराम ट्रेडर्स")
        route = st.text_input("📍 मार्ग (Route)", placeholder="नाशिक → पुणे")
        c3, c4 = st.columns(2)
        freight = c3.number_input("💰 एकूण भाडे (₹)", min_value=0, step=500)
        paid = c4.number_input("💵 जमा रक्कम (₹)", min_value=0, step=500)
        c5, c6 = st.columns(2)
        diesel = c5.number_input("⛽ डिझेल (₹)", min_value=0, step=100)
        other = c6.number_input("🛣️ टोल + भत्ता (₹)", min_value=0, step=100)
        with st.expander("🧾 GST तपशील जोडा (ऐच्छिक)"):
            gstin = st.text_input("पार्टी GSTIN", placeholder="27AABCU9603R1ZM")
            gst_opt = st.selectbox("GST प्रकार", ["0% विना-GST", "5% RCM (पार्टी भरेल)", "12% Forward Charge"])
        if st.form_submit_button("✅ ट्रिप सेव्ह करा") and veh:
            gst_amt, tot, due, prof = calc_trip_financials(freight, diesel, other, paid, gst_opt)
            inv = f"INV-{datetime.now().strftime('%y%m%d%H%M')}"
            conn = get_conn()
            conn.execute("INSERT INTO trips VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                         (tenant_id, inv, str(date.today()), veh.upper(), party, gstin.upper(), route,
                          freight, gst_opt.split()[0], gst_amt, tot, paid, due, diesel, other, prof, "Synced", "Entry"))
            conn.commit()
            st.success("✅ ट्रिप सेव्ह झाली!")
            st.rerun()
