import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime, date, timedelta

# --- 1. PAGE & CLEAN MOBILE APP CSS ---
st.set_page_config(page_title="TMS — Transport Khata", page_icon="🚛", layout="centered", initial_sidebar_state="collapsed")

st.markdown("""
<style>
  #MainMenu, footer, header {visibility: hidden;}
  .block-container {padding-top: 1rem !important; max-width: 520px !important;}
  .stApp {background-color: #F3F4F6; color: #111827; font-family: sans-serif;}
  .topbar {background: linear-gradient(135deg, #0F172A, #1D4ED8); color: #fff; padding: 16px 20px; border-radius: 18px; display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;}
  .hero {background: #fff; padding: 18px; border-radius: 18px; box-shadow: 0 2px 10px rgba(0,0,0,0.05); margin-bottom: 12px;}
  .grid2 {display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 10px;}
  .pill {padding: 10px 12px; border-radius: 12px; font-size: 12px; font-weight: 600;}
  .card {background: #fff; padding: 14px; border-radius: 14px; margin-bottom: 8px; border: 1px solid #E5E7EB; display: flex; justify-content: space-between; align-items: center;}
  .alert {background: #FEF2F2; border-left: 4px solid #EF4444; color: #991B1B; padding: 8px 12px; border-radius: 8px; font-size: 13px; margin-bottom: 8px;}
  .stButton>button {border-radius: 12px !important; font-weight: 700 !important; background: #1D4ED8 !important; color: #fff !important; border: none !important;}
</style>
""", unsafe_allow_html=True)

# --- 2. LOCAL DATABASE (OFFLINE-FIRST SQLITE) ---
conn = sqlite3.connect("tms_v1.db", check_same_thread=False)
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS trips (
    id INTEGER PRIMARY KEY AUTOINCREMENT, inv TEXT, dt TEXT, veh TEXT, party TEXT, gstin TEXT,
    route TEXT, freight REAL, gst_type TEXT, gst_amt REAL, total REAL, paid REAL, due REAL,
    diesel REAL, other REAL, profit REAL, status TEXT)""")
c.execute("""CREATE TABLE IF NOT EXISTS vehicles (
    veh TEXT PRIMARY KEY, ins TEXT, per TEXT, puc TEXT)""")
c.execute("""CREATE TABLE IF NOT EXISTS salary (
    id INTEGER PRIMARY KEY AUTOINCREMENT, dt TEXT, name TEXT, amt REAL, note TEXT)""")
conn.commit()

# --- 3. TOP BAR & ROLE / FLEET / LANGUAGE CONTROLS ---
st.markdown('<div class="topbar"><div><b style="font-size:20px;">🚛 TMS</b><br><span style="font-size:12px; color:#93C5FD;">Smart Transport Khata</span></div><span style="background:#065F46; color:#34D399; padding:4px 10px; border-radius:20px; font-size:11px;">● OFFLINE-READY</span></div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
lang = c1.selectbox("Lang", ["मराठी", "हिंदी", "English"], label_visibility="collapsed")
role = c2.selectbox("Role", ["👑 Owner", "📒 Munim", "🛞 Driver"], label_visibility="collapsed")
fleet = c3.selectbox("Fleet", ["🟢 1-3 Trucks", "🔵 4+ Trucks"], label_visibility="collapsed")

T = {
    "मराठी": ["निव्वळ नफा", "एकूण भाडे", "येणे बाकी (उधारी)", "डिझेल+इतर खर्च", "पगार खर्च", "खातेबुक", "नवीन ट्रिप", "उधारी", "गाड्या", "पगार व GST"],
    "हिंदी": ["शुद्ध लाभ", "कुल भाड़ा", "बकाया (उधारी)", "डीजल+अन्य खर्च", "वेतन खर्च", "खाताबही", "नई ट्रिप", "उधारी", "गाड़ियां", "वेतन और GST"],
    "English": ["Net Profit", "Total Freight", "Due (Udhaar)", "Fuel+Other Exp", "Salary Paid", "Khata Feed", "Add Trip", "Udhaar", "Vehicles", "Salary & GST"]
}[lang]

df_t = pd.read_sql("SELECT * FROM trips ORDER BY id DESC", conn)
df_v = pd.read_sql("SELECT * FROM vehicles", conn)
df_s = pd.read_sql("SELECT * FROM salary ORDER BY id DESC", conn)

# --- 4. RTO / INSURANCE / PUC EXPIRY ALERTS ---
if not df_v.empty:
    limit = date.today() + timedelta(days=30)
    for _, r in df_v.iterrows():
        for col, lbl in [("ins", "Insurance"), ("per", "Permit"), ("puc", "PUC")]:
            try:
                if datetime.strptime(r[col], "%Y-%m-%d").date() <= limit:
                    st.markdown(f'<div class="alert">⚠️ <b>{r["veh"]}</b>: {lbl} मुदत {r[col]} ला संपत आहे!</div>', unsafe_allow_html=True)
            except: pass

# =========================================================
# MODE A: DRIVER MODE (SIMPLE & ZERO SENSITIVE DATA)
# =========================================================
if "Driver" in role:
    st.subheader("🛞 आजची ट्रिप व खर्च (Driver)")
    with st.form("drv_form", clear_on_submit=True):
        veh = st.text_input("🚛 गाडी नंबर*", placeholder="MH-15-AB-1234")
        party = st.text_input("🏢 पार्टीचे नाव*", placeholder="श्रीराम ट्रेडर्स")
        route = st.text_input("📍 मार्ग (Route)", placeholder="नाशिक - मुंबई")
        d1, d2 = st.columns(2)
        diesel = d1.number_input("⛽ डिझेल (₹)", min_value=0, step=100)
        toll = d2.number_input("🛣️ टोल + इतर (₹)", min_value=0, step=100)
        bhatta = st.number_input("💵 माझा भत्ता / Bhatta (₹)", min_value=0, step=100)
        pod = st.text_input("📦 LR / पावती नंबर", placeholder="LR-101 / पावती फोटो सोबत")
        if st.form_submit_button("✅ ट्रिप सेव्ह करा", use_container_width=True) and veh:
            inv = f"LR-{datetime.now().strftime('%H%M%S')}"
            c.execute("INSERT INTO trips VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                      (inv, str(date.today()), veh.upper(), party, "", route, 0, "Pending", 0, 0, 0, 0, diesel, toll+bhatta, -(diesel+toll+bhatta), f"Driver ({pod})"))
            conn.commit()
            st.success("✅ ट्रिप सेव्ह झाली! मालक/मुनीम यांना पाठवली आहे.")
            st.rerun()

# =========================================================
# MODE B: OWNER & MUNIM MODE
# =========================================================
else:
    rev = df_t["freight"].sum() if not df_t.empty else 0
    due = df_t["due"].sum() if not df_t.empty else 0
    exp = (df_t["diesel"].sum() + df_t["other"].sum()) if not df_t.empty else 0
    sal = df_s["amt"].sum() if not df_s.empty else 0
    prof = (df_t["profit"].sum() - sal) if not df_t.empty else -sal

    if "Owner" in role:
        p_col = "#059669" if prof >= 0 else "#DC2626"
        st.markdown(f"""
        <div class="hero">
          <div style="font-size:11px; color:#6B7280; font-weight:700;">{T[0]}</div>
          <div style="font-size:28px; font-weight:800; color:{p_col};">₹ {prof:,.0f}</div>
          <div class="grid2">
            <div class="pill" style="background:#EFF6FF; color:#1D4ED8;">{T[1]}<br><b style="font-size:16px;">₹ {rev:,.0f}</b></div>
            <div class="pill" style="background:#FFFBEB; color:#B45309;">{T[2]}<br><b style="font-size:16px;">₹ {due:,.0f}</b></div>
            <div class="pill" style="background:#FEF2F2; color:#DC2626;">{T[3]}<br><b style="font-size:16px;">₹ {exp:,.0f}</b></div>
            <div class="pill" style="background:#ECFDF5; color:#059669;">{T[4]}<br><b style="font-size:16px;">₹ {sal:,.0f}</b></div>
          </div>
        </div>""", unsafe_allow_html=True)
    else:
        st.info(f"📒 मुनीम डॅशबोर्ड • आजची एकूण उधारी: ₹{due:,.0f} | एकूण ट्रिप्स: {len(df_t)}")

    tabs = [f"🏠 {T[5]}", f"➕ {T[6]}", f"💰 {T[7]}", f"🚛 {T[8]}"]
    if "4+" in fleet:
        tabs.append(f"🧾 {T[9]}")
    t_objs = st.tabs(tabs)

    with t_objs[0]:
        if not df_t.empty:
            for _, r in df_t.iterrows():
                tag_bg, tag_txt = ("#FEF3C7", f"बाकी: ₹{r['due']:,.0f}") if r['due'] > 0 else ("#DCFCE7", "जमा पूर्ण")
                right_val = f"₹{r['profit']:,.0f}" if "Owner" in role else f"₹{r['total']:,.0f}"
                st.markdown(f"""
                <div class="card">
                  <div><b>{r['party']}</b> • <span style="color:#1D4ED8;">{r['veh']}</span><br>
                  <span style="font-size:12px; color:#6B7280;">{r['route']} | {r['dt']} | {r['gst_type']}</span></div>
                  <div style="text-align:right;"><b>{right_val}</b><br>
                  <span style="background:{tag_bg}; font-size:10px; padding:2px 6px; border-radius:8px;">{tag_txt}</span></div>
                </div>""", unsafe_allow_html=True)
            st.download_button("📥 CSV Backup डाउनलोड करा", df_t.to_csv(index=False).encode("utf-8"), "TMS_Khata.csv", "text/csv", use_container_width=True)
        else:
            st.info("अजून एकही ट्रिप नाही. '➕ नवीन ट्रिप' वर जाऊन एन्ट्री करा.")

    with t_objs[1]:
        with st.form("add_trip", clear_on_submit=True):
            c1, c2 = st.columns(2)
            dt = c1.date_input("📅 तारीख", date.today())
            veh = c2.text_input("🚛 गाडी नंबर*", placeholder="MH-15-AB-1234")
            c3, c4 = st.columns(2)
            party = c3.text_input("🏢 पार्टी नाव*", placeholder="श्रीराम ट्रेडर्स")
            gstin = c4.text_input("🔢 पार्टी GSTIN (ऐच्छिक)", placeholder="27AABCU9603R1ZM")
            route = st.text_input("📍 मार्ग", placeholder="नाशिक - पुणे")
            c5, c6 = st.columns(2)
            freight = c5.number_input("💰 मूळ भाडे (₹)", min_value=0, step=500)
            gst_opt = c6.selectbox("🧾 GST नियम", ["5% RCM (पार्टी भरेल)", "12% Forward Charge", "0% विना-GST"])
            c7, c8 = st.columns(2)
            paid = c7.number_input("💵 जमा रक्कम (₹)", min_value=0, step=500)
            diesel = c8.number_input("⛽ डिझेल (₹)", min_value=0, step=100)
            other = st.number_input("🛣️ टोल + भत्ता + इतर (₹)", min_value=0, step=100)
            if st.form_submit_button("✅ ट्रिप सेव्ह करा", use_container_width=True) and veh:
                g_amt = round(freight * 0.12, 2) if "12%" in gst_opt else (round(freight * 0.05, 2) if "5%" in gst_opt else 0)
                tot = freight + g_amt if "12%" in gst_opt else freight
                inv = f"INV-{datetime.now().strftime('%y%m%d%H%M')}"
                c.execute("INSERT INTO trips VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                          (inv, str(dt), veh.upper(), party, gstin.upper(), route, freight, gst_opt.split()[0], g_amt, tot, paid, max(0, tot-paid), diesel, other, freight-(diesel+other), "Done"))
                conn.commit()
                st.success("✅ ट्रिप सेव्ह झाली!")
                st.rerun()

    with t_objs[2]:
        due_df = df_t[df_t["due"] > 0] if not df_t.empty else pd.DataFrame()
        if not due_df.empty:
            for _, r in due_df.iterrows():
                st.markdown(f'<div class="card"><div><b>{r["inv"]} • {r["party"]}</b><br><span style="font-size:12px;">{r["veh"]} | {r["dt"]}</span></div><b style="color:#B45309;">₹{r["due"]:,.0f}</b></div>', unsafe_allow_html=True)
            with st.form("clear_due"):
                sel = st.selectbox("बिल निवडा", due_df["inv"].tolist())
                amt = st.number_input("जमा झालेली रक्कम (₹)", min_value=1, step=500)
                if st.form_submit_button("💵 जमा नोंदवा", use_container_width=True):
                    row = due_df[due_df["inv"] == sel].iloc[0]
                    c.execute("UPDATE trips SET paid=?, due=? WHERE inv=?", (row["paid"]+amt, max(0, row["due"]-amt), sel))
                    conn.commit()
                    st.success("✅ उधारी अपडेट झाली!")
                    st.rerun()
        else:
            st.success("🎉 कोणाकडेही उधारी बाकी नाही!")

    with t_objs[3]:
        with st.form("add_veh", clear_on_submit=True):
            v = st.text_input("🚛 गाडी नंबर*", placeholder="MH-15-XY-9999")
            d1, d2, d3 = st.columns(3)
            ins = d1.date_input("Insurance", date.today() + timedelta(days=180))
            per = d2.date_input("Permit", date.today() + timedelta(days=365))
            puc = d3.date_input("PUC", date.today() + timedelta(days=90))
            if st.form_submit_button("💾 गाडी सेव्ह करा", use_container_width=True) and v:
                c.execute("INSERT OR REPLACE INTO vehicles VALUES (?,?,?,?)", (v.upper(), str(ins), str(per), str(puc)))
                conn.commit()
                st.success("✅ गाडी सेव्ह झाली!")
                st.rerun()
        for _, vr in df_v.iterrows():
            st.markdown(f'<div class="card"><div><b>🚛 {vr["veh"]}</b><br><span style="font-size:11px; color:#1D4ED8;">Ins: {vr["ins"]} | Per: {vr["per"]} | PUC: {vr["puc"]}</span></div></div>', unsafe_allow_html=True)

    if "4+" in fleet:
        with t_objs[4]:
            with st.form("sal_form", clear_on_submit=True):
                s_name = st.text_input("👷 ड्रायव्हर / कर्मचारी नाव*")
                s_amt = st.number_input("💵 पगार रक्कम (₹)", min_value=0, step=500)
                if st.form_submit_button("पगार नोंदवा", use_container_width=True) and s_name:
                    c.execute("INSERT INTO salary VALUES (NULL,?,?,?,?)", (str(date.today()), s_name, s_amt, "Salary"))
                    conn.commit()
                    st.success("✅ पगार नोंदवला!")
                    st.rerun()
            if not df_t.empty:
                st.download_button("📊 GSTR-1 Report डाउनलोड करा (CSV)", df_t[["inv","dt","party","gstin","freight","gst_type","gst_amt","total"]].to_csv(index=False).encode("utf-8"), "TMS_GSTR1.csv", "text/csv", use_container_width=True)
