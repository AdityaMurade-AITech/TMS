import streamlit as st
import pandas as pd
import sqlite3
import os
from datetime import datetime, date, timedelta

# --- 1. INDEPENDENT BRANDING CONFIG (Easy to swap logo later) ---
APP_NAME = "TMS"
APP_TAGLINE = "Smart Transport & Profit Khata"
APP_LOGO_PATH = "assets/tms_logo.png"  # Place custom logo here anytime

st.set_page_config(page_title=f"{APP_NAME} — Transport Khata", page_icon="🚛", layout="centered", initial_sidebar_state="collapsed")

# --- 2. FORCE CLEAN LIGHT FINTECH UI (FIXES INVISIBLE TEXT) ---
st.markdown("""
<style>
  #MainMenu, footer, header, [data-testid="stToolbar"] {visibility: hidden; display: none;}
  .block-container {padding-top: 0.8rem !important; padding-bottom: 3rem !important; max-width: 500px !important;}
  .stApp, [data-testid="stAppViewContainer"] {background-color: #F1F5F9 !important; color: #0F172A !important;}
  label, p, span, div, h1, h2, h3, h4, .stMarkdown, [data-testid="stWidgetLabel"] p {color: #0F172A !important;}

  .topbar {
      background: linear-gradient(135deg, #0F172A 0%, #1E40AF 100%) !important;
      padding: 16px 18px; border-radius: 18px; display: flex; justify-content: space-between;
      align-items: center; box-shadow: 0 6px 16px rgba(30, 64, 175, 0.25); margin-bottom: 12px;
  }
  .topbar b, .topbar span {color: #FFFFFF !important;}
  .topbar .sub {color: #93C5FD !important; font-size: 12px;}
  .sync-ok {background: #065F46 !important; color: #34D399 !important; padding: 4px 10px; border-radius: 20px; font-size: 11px; font-weight: 700;}
  .sync-pend {background: #92400E !important; color: #FDE68A !important; padding: 4px 10px; border-radius: 20px; font-size: 11px; font-weight: 700;}

  div[data-baseweb="select"] > div, div[data-baseweb="input"] > div, div[data-baseweb="base-input"] {
      background-color: #FFFFFF !important; border: 1.5px solid #CBD5E1 !important; border-radius: 12px !important;
  }
  input {color: #0F172A !important; -webkit-text-fill-color: #0F172A !important; background-color: #FFFFFF !important;}
  button[data-testid="stNumberInputStepDown"], button[data-testid="stNumberInputStepUp"] {background-color: #E2E8F0 !important; color: #0F172A !important;}

  .hero {background: #FFFFFF !important; padding: 18px; border-radius: 18px; border: 1px solid #E2E8F0; box-shadow: 0 4px 12px rgba(0,0,0,0.04); margin: 10px 0 14px 0;}
  .grid2 {display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px;}
  .pill {padding: 12px; border-radius: 14px; font-size: 12px; font-weight: 600;}

  button[data-baseweb="tab"] {background-color: #FFFFFF !important; border-radius: 10px !important; margin-right: 4px !important; padding: 6px 12px !important; border: 1px solid #E2E8F0 !important;}
  button[data-baseweb="tab"] p {color: #334155 !important; font-weight: 700 !important; font-size: 13px !important;}
  button[data-baseweb="tab"][aria-selected="true"] {background-color: #1E40AF !important; border-color: #1E40AF !important;}
  button[data-baseweb="tab"][aria-selected="true"] p {color: #FFFFFF !important;}

  [data-testid="stForm"] {background-color: #FFFFFF !important; padding: 16px !important; border-radius: 16px !important; border: 1px solid #E2E8F0 !important;}
  .stButton > button, [data-testid="stFormSubmitButton"] > button {background: linear-gradient(135deg, #2563EB, #1D4ED8) !important; border-radius: 12px !important; border: none !important; padding: 10px 16px !important; width: 100% !important;}
  .stButton > button p, [data-testid="stFormSubmitButton"] > button p {color: #FFFFFF !important; font-weight: 700 !important; font-size: 15px !important;}

  .card {background: #FFFFFF !important; padding: 14px 16px; border-radius: 14px; margin-bottom: 10px; border: 1px solid #E2E8F0; display: flex; justify-content: space-between; align-items: center;}
  .alert {background: #FEF2F2 !important; border-left: 4px solid #EF4444; padding: 10px 12px; border-radius: 10px; font-size: 13px; margin-bottom: 8px;}
</style>
""", unsafe_allow_html=True)

# --- 3. MULTI-TENANT LOCAL DATABASE ---
conn = sqlite3.connect("tms_production_v1.db", check_same_thread=False)
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS trips (
    id INTEGER PRIMARY KEY AUTOINCREMENT, tenant_id TEXT, inv TEXT, dt TEXT, veh TEXT, party TEXT, gstin TEXT,
    route TEXT, freight REAL, gst_type TEXT, gst_amt REAL, total REAL, paid REAL, due REAL,
    diesel REAL, other REAL, profit REAL, sync_status TEXT, pod_info TEXT)""")
c.execute("""CREATE TABLE IF NOT EXISTS vehicles (
    tenant_id TEXT, veh TEXT PRIMARY KEY, ins TEXT, per TEXT, puc TEXT)""")
c.execute("""CREATE TABLE IF NOT EXISTS salary (
    id INTEGER PRIMARY KEY AUTOINCREMENT, tenant_id TEXT, dt TEXT, name TEXT, amt REAL)""")
conn.commit()

# --- 4. ROLE-BASED ACCESS CONTROL (PIN SECURITY) ---
# Demo PINs: 1111 = Owner | 2222 = Munim | 3333 = Driver (Assigned to MH-15-AB-1234)
ACCOUNTS = {
    "1111": {"role": "Owner", "tenant": "A001", "name": "मालक (Agency A)", "veh": None},
    "2222": {"role": "Munim", "tenant": "A001", "name": "मुनीम (Branch 1)", "veh": None},
    "3333": {"role": "Driver", "tenant": "A001", "name": "राजू ड्रायव्हर (D105)", "veh": "MH-15-AB-1234"}
}

if "user" not in st.session_state:
    st.session_state.user = None

# Top Branding Header
df_pending = pd.read_sql("SELECT COUNT(*) as cnt FROM trips WHERE sync_status='Pending'", conn)["cnt"].iloc[0]
sync_badge = f'<span class="sync-pend">🟠 {df_pending} Pending Sync</span>' if df_pending > 0 else '<span class="sync-ok">🟢 Synced • Offline-Ready</span>'

st.markdown(f"""
<div class="topbar">
  <div>
    <b style="font-size:20px;">{APP_NAME}</b> <span style="font-size:11px; background:rgba(255,255,255,0.15); padding:2px 6px; border-radius:6px;">A001</span><br>
    <span class="sub">{APP_TAGLINE}</span>
  </div>
  {sync_badge}
</div>
""", unsafe_allow_html=True)

# --- LOGIN SCREEN (Enforces Role & Tenant Isolation) ---
if not st.session_state.user:
    st.markdown("### 🔐 लॉगिन करा (Enter Access PIN)")
    st.caption("डेमो PIN: **1111** (मालक) | **2222** (मुनीम) | **3333** (ड्रायव्हर)")
    with st.form("login_form"):
        pin = st.text_input("तुमचा 4-अंकी PIN टाका", type="password", max_chars=4, placeholder="••••")
        if st.form_submit_button("➡️ आत प्रवेश करा"):
            if pin in ACCOUNTS:
                st.session_state.user = ACCOUNTS[pin]
                st.rerun()
            else:
                st.error("❌ चुकीचा PIN! कृपया 1111, 2222 किंवा 3333 वापरा.")
    st.stop()

user = st.session_state.user
tenant = user["tenant"]

# Compact Top User Bar
u_col1, u_col2 = st.columns([3, 1])
u_col1.markdown(f"👤 **{user['name']}** (`{user['role']}`)")
if u_col2.button("🚪 बाहेर"):
    st.session_state.user = None
    st.rerun()

df_t = pd.read_sql("SELECT * FROM trips WHERE tenant_id=? ORDER BY id DESC", conn, params=(tenant,))
df_v = pd.read_sql("SELECT * FROM vehicles WHERE tenant_id=?", conn, params=(tenant,))
df_s = pd.read_sql("SELECT * FROM salary WHERE tenant_id=? ORDER BY id DESC", conn, params=(tenant,))

# =========================================================
# 1. DRIVER MODE (ULTRA-SIMPLE 5 ACTIONS • ZERO FINANCIAL DATA)
# =========================================================
if user["role"] == "Driver":
    st.subheader(f"🚛 माझी ट्रिप • {user['veh']}")
    with st.form("driver_simple_form", clear_on_submit=True):
        route = st.text_input("📍 मार्ग (Route)*", placeholder="उदा. नाशिक → पुणे")
        c1, c2 = st.columns(2)
        diesel = c1.number_input("⛽ Diesel (₹)", min_value=0, step=100)
        toll = c2.number_input("🛣️ Toll / भत्ता (₹)", min_value=0, step=100)
        rec_photo = st.file_uploader("📷 डिझेल पावती (Receipt)", type=["jpg", "png", "jpeg"])
        pod_photo = st.file_uploader("📦 डिलिव्हरी POD फोटो", type=["jpg", "png", "jpeg"])
        
        if st.form_submit_button("✅ सेव्ह करा") and route:
            inv = f"LR-{datetime.now().strftime('%H%M%S')}"
            pod_txt = f"Receipt:{'Yes' if rec_photo else 'No'} | POD:{'Yes' if pod_photo else 'No'}"
            c.execute("INSERT INTO trips VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                      (tenant, inv, str(date.today()), user["veh"], "Driver Trip", "", route,
                       0.0, "Pending", 0.0, 0.0, 0.0, 0.0, diesel, toll, -(diesel+toll), "Pending", pod_txt))
            conn.commit()
            st.success("🟠 Offline — Data सुरक्षितपणे फोनमध्ये सेव्ह आहे! रेंज आल्यावर Sync होईल.")
            st.rerun()

    # Show only this driver's submitted entries (No profit/freight shown)
    my_trips = df_t[df_t["veh"] == user["veh"]]
    if not my_trips.empty:
        st.markdown("#### 📋 माझ्या नोंदवलेल्या ट्रिप्स")
        for _, r in my_trips.iterrows():
            st.markdown(f"""
            <div class="card">
              <div><b>📍 {r['route']}</b><br><span style="font-size:12px;">📅 {r['dt']} • {r['pod_info']}</span></div>
              <div style="text-align:right;"><b>खर्च: ₹{(r['diesel']+r['other']):,.0f}</b><br>
              <span style="font-size:11px; color:#B45309 !important;">{r['sync_status']}</span></div>
            </div>""", unsafe_allow_html=True)

# =========================================================
# 2. OWNER & MUNIM MODE (FINTECH UI + PROGRESSIVE COMPLEXITY)
# =========================================================
else:
    # Sync Notification Banner for Owner/Munim
    if df_pending > 0:
        if st.button(f"🔄 {df_pending} नवीन Driver नोंदी Sync करा (Approve & Sync)"):
            c.execute("UPDATE trips SET sync_status='Synced' WHERE tenant_id=? AND sync_status='Pending'", (tenant,))
            conn.commit()
            st.success("✅ सर्व नोंदी Sync झाल्या!")
            st.rerun()

    # RTO / Insurance / PUC Alerts
    if not df_v.empty:
        limit = date.today() + timedelta(days=30)
        for _, r in df_v.iterrows():
            for col, lbl in [("ins", "Insurance"), ("per", "Permit"), ("puc", "PUC")]:
                try:
                    if datetime.strptime(r[col], "%Y-%m-%d").date() <= limit:
                        st.markdown(f'<div class="alert">⚠️ <b>{r["veh"]}</b>: {lbl} मुदत {r[col]} ला संपत आहे!</div>', unsafe_allow_html=True)
                except:
                    pass

    # UI Complexity Profile (Not a security role)
    fleet_profile = st.selectbox("Fleet View", ["🟢 1–3 Trucks (Simple)", "🔵 4–10 Trucks (Standard)", "🟣 11+ Trucks (Advanced)"], label_visibility="collapsed")

    rev = df_t["freight"].sum() if not df_t.empty else 0
    due = df_t["due"].sum() if not df_t.empty else 0
    exp = (df_t["diesel"].sum() + df_t["other"].sum()) if not df_t.empty else 0
    sal = df_s["amt"].sum() if not df_s.empty else 0
    prof = (df_t["profit"].sum() - sal) if not df_t.empty else -sal

    if user["role"] == "Owner":
        p_col = "#059669" if prof >= 0 else "#DC2626"
        st.markdown(f"""
        <div class="hero">
          <div style="font-size:12px; font-weight:700; color:#475569 !important;">खरा निव्वळ नफा (Actual Net Profit)</div>
          <div style="font-size:30px; font-weight:800; color:{p_col} !important;">₹ {prof:,.0f}</div>
          <div class="grid2">
            <div class="pill" style="background:#EFF6FF;"><span style="color:#1E40AF !important;">एकूण भाडे</span><br><b style="font-size:16px; color:#1E40AF !important;">₹ {rev:,.0f}</b></div>
            <div class="pill" style="background:#FFFBEB;"><span style="color:#B45309 !important;">येणे बाकी (उधारी)</span><br><b style="font-size:16px; color:#B45309 !important;">₹ {due:,.0f}</b></div>
            <div class="pill" style="background:#FEF2F2;"><span style="color:#DC2626 !important;">डिझेल + इतर खर्च</span><br><b style="font-size:16px; color:#DC2626 !important;">₹ {exp:,.0f}</b></div>
            <div class="pill" style="background:#ECFDF5;"><span style="color:#059669 !important;">पगार खर्च</span><br><b style="font-size:16px; color:#059669 !important;">₹ {sal:,.0f}</b></div>
          </div>
        </div>""", unsafe_allow_html=True)
    else:
        st.info(f"📒 मुनीम डॅशबोर्ड • एकूण उधारी: ₹{due:,.0f} | एकूण ट्रिप्स: {len(df_t)}")

    # Progressive Tabs
    tabs = ["🏠 खातेबुक", "➕ ट्रिप", "💰 उधारी", "🚛 गाड्या"]
    if "1–3" not in fleet_profile:
        tabs.append("🧾 पगार & GST")
    t_objs = st.tabs(tabs)

    # TAB 1: KHATA FEED
    with t_objs[0]:
        if not df_t.empty:
            for _, r in df_t.iterrows():
                tag_bg, tag_col, tag_txt = ("#FEF3C7", "#B45309", f"बाकी: ₹{r['due']:,.0f}") if r['due'] > 0 else ("#DCFCE7", "#15803D", "जमा पूर्ण")
                right_val = f"₹{r['profit']:,.0f}" if user["role"] == "Owner" else f"₹{r['total']:,.0f}"
                st.markdown(f"""
                <div class="card">
                  <div><b>{r['party']}</b> • <b style="color:#1D4ED8 !important;">{r['veh']}</b><br>
                  <span style="font-size:12px; color:#475569 !important;">{r['route']} | {r['dt']}</span></div>
                  <div style="text-align:right;"><b style="font-size:16px;">{right_val}</b><br>
                  <span style="background:{tag_bg}; color:{tag_col} !important; font-size:11px; font-weight:700; padding:2px 8px; border-radius:8px;">{tag_txt}</span></div>
                </div>""", unsafe_allow_html=True)
            st.download_button("📥 CSV Backup डाउनलोड करा", df_t.to_csv(index=False).encode("utf-8"), "TMS_Khata.csv", "text/csv")
        else:
            st.info("अजून एकही ट्रिप नाही. '➕ ट्रिप' वर जाऊन पहिली एन्ट्री करा.")

    # TAB 2: CLEAN PROGRESSIVE TRIP ENTRY (Simple Core + Optional GST)
    with t_objs[1]:
        with st.form("clean_trip_form", clear_on_submit=True):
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

            # Progressive Disclosure: GST hidden unless needed
            with st.expander("🧾 GST तपशील जोडा (ऐच्छिक / Optional)"):
                gstin = st.text_input("पार्टी GSTIN", placeholder="27AABCU9603R1ZM")
                gst_opt = st.selectbox("GST प्रकार", ["0% विना-GST", "5% RCM (पार्टी भरेल)", "12% Forward Charge"])

            if st.form_submit_button("✅ ट्रिप सेव्ह करा") and veh:
                g_amt = round(freight * 0.12, 2) if "12%" in gst_opt else (round(freight * 0.05, 2) if "5%" in gst_opt else 0)
                tot = freight + g_amt if "12%" in gst_opt else freight
                inv = f"INV-{datetime.now().strftime('%y%m%d%H%M')}"
                c.execute("INSERT INTO trips VALUES (NULL,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                          (tenant, inv, str(date.today()), veh.upper(), party, gstin.upper(), route,
                           freight, gst_opt.split()[0], g_amt, tot, paid, max(0, tot-paid), diesel, other, freight-(diesel+other), "Synced", "Owner Entry"))
                conn.commit()
                st.success("✅ ट्रिप सेव्ह झाली!")
                st.rerun()

    # TAB 3: UDHAAR
    with t_objs[2]:
        due_df = df_t[df_t["due"] > 0] if not df_t.empty else pd.DataFrame()
        if not due_df.empty:
            for _, r in due_df.iterrows():
                st.markdown(f'<div class="card"><div><b>{r["inv"]} • {r["party"]}</b><br><span style="font-size:12px;">{r["veh"]} | {r["dt"]}</span></div><b style="color:#B45309 !important;">₹{r["due"]:,.0f}</b></div>', unsafe_allow_html=True)
            with st.form("clear_due"):
                sel = st.selectbox("बिल निवडा", due_df["inv"].tolist())
                amt = st.number_input("जमा रक्कम (₹)", min_value=1, step=500)
                if st.form_submit_button("💵 जमा नोंदवा"):
                    row = due_df[due_df["inv"] == sel].iloc[0]
                    c.execute("UPDATE trips SET paid=?, due=? WHERE inv=? AND tenant_id=?", (row["paid"]+amt, max(0, row["due"]-amt), sel, tenant))
                    conn.commit()
                    st.success("✅ उधारी अपडेट झाली!")
                    st.rerun()
        else:
            st.success("🎉 कोणाकडेही उधारी बाकी नाही!")

    # TAB 4: VEHICLES
    with t_objs[3]:
        with st.form("add_veh", clear_on_submit=True):
            v = st.text_input("🚛 गाडी नंबर*", placeholder="MH-15-AB-1234")
            d1, d2, d3 = st.columns(3)
            ins = d1.date_input("Insurance", date.today() + timedelta(days=180))
            per = d2.date_input("Permit", date.today() + timedelta(days=365))
            puc = d3.date_input("PUC", date.today() + timedelta(days=90))
            if st.form_submit_button("💾 गाडी सेव्ह करा") and v:
                c.execute("INSERT OR REPLACE INTO vehicles VALUES (?,?,?,?,?)", (tenant, v.upper(), str(ins), str(per), str(puc)))
                conn.commit()
                st.success("✅ गाडी सेव्ह झाली!")
                st.rerun()
        for _, vr in df_v.iterrows():
            st.markdown(f'<div class="card"><div><b>🚛 {vr["veh"]}</b><br><span style="font-size:11px; color:#1D4ED8 !important;">Ins: {vr["ins"]} | Per: {vr["per"]} | PUC: {vr["puc"]}</span></div></div>', unsafe_allow_html=True)

    # TAB 5: SALARY & GSTR-1 (4+ Trucks)
    if "1–3" not in fleet_profile:
        with t_objs[4]:
            with st.form("sal_form", clear_on_submit=True):
                s_name = st.text_input("👷 ड्रायव्हर / कर्मचारी नाव*")
                s_amt = st.number_input("💵 पगार रक्कम (₹)", min_value=0, step=500)
                if st.form_submit_button("💵 पगार नोंदवा") and s_name:
                    c.execute("INSERT INTO salary VALUES (NULL,?,?,?,?)", (tenant, str(date.today()), s_name, s_amt))
                    conn.commit()
                    st.success("✅ पगार नोंदवला!")
                    st.rerun()
            if not df_t.empty:
                st.download_button("📊 GSTR-1 Report डाउनलोड करा (CSV)", df_t[["inv","dt","party","gstin","freight","gst_type","gst_amt","total"]].to_csv(index=False).encode("utf-8"), "TMS_GSTR1.csv", "text/csv")
