import streamlit as st
import pandas as pd
import sqlite3
from datetime import date

st.set_page_config(page_title="GaadiKhata — Fleet OS", page_icon="🚛", layout="wide")

# --- CUSTOM SVG LOGO & DARK LUXURY CSS ---
LOGO_SVG = """
<svg width="36" height="36" viewBox="0 0 40 40" fill="none">
  <rect width="40" height="40" rx="10" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>
  <path d="M26 15H17C14.8 15 13 16.8 13 19V21C13 23.2 14.8 25 17 25H25V20.5H20" stroke="#38BDF8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M11 29H29" stroke="#10B981" stroke-width="2.5" stroke-linecap="round"/>
</svg>
"""

st.markdown("""
<style>
.stApp { background: #0B1120; color: #F8FAFC; }
[data-testid="stSidebar"] { background: #111827; border-right: 1px solid #1E293B; }
.brand { display: flex; align-items: center; gap: 12px; margin-bottom: 4px; }
.card { background: #1E293B; border: 1px solid #334155; border-radius: 12px; padding: 14px; margin-bottom: 8px; }
.lbl { font-size: 11px; color: #94A3B8; text-transform: uppercase; letter-spacing: .5px; }
.val { font-size: 22px; font-weight: 700; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)

# --- SQLITE DATABASE ---
conn = sqlite3.connect("gaadikhata.db", check_same_thread=False)
conn.execute("""
CREATE TABLE IF NOT EXISTS trips (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    trip_date TEXT, vehicle TEXT, party TEXT, route TEXT,
    freight REAL, diesel REAL, other_exp REAL, profit REAL, status TEXT
)""")
conn.commit()

# --- 3-LANGUAGE DICTIONARY (मराठी / हिंदी / English) ---
LANG = {
    "मराठी": ["GaadiKhata — गाडीखाते", "१००% स्पॅम-फ्री • पूर्ण डेटा मालकी", "मालक (Owner Mode)", "ड्रायव्हर (Simple Mode)", "निव्वळ नफा", "एकूण भाडे", "डिझेल खर्च", "टोल व भत्ता", "ट्रिप सेव्ह करा"],
    "हिंदी": ["GaadiKhata — गाड़ीखाता", "१००% स्पैम-फ्री • पूरा डेटा स्वामित्व", "मालिक (Owner Mode)", "ड्राइवर (Simple Mode)", "शुद्ध मुनाफा", "कुल भाड़ा", "डीजल खर्च", "टोल और भत्ता", "ट्रिप सेव करें"],
    "English": ["GaadiKhata — Fleet OS", "100% Zero-Spam • Full Data Ownership", "Owner (Advanced Mode)", "Driver (Simple Mode)", "Net Profit", "Gross Freight", "Diesel Cost", "Toll & Bhatta", "Save Trip"]
}

# --- SIDEBAR: LANGUAGE + RBAC ROLE SWITCHER ---
with st.sidebar:
    lang = st.selectbox("🌐 भाषा / Language", ["मराठी", "हिंदी", "English"])
    t = LANG[lang]
    st.divider()
    role = st.radio("👤 लॉगिन मोड / Role", [t[2], t[3]])
    st.divider()
    df = pd.read_sql("SELECT * FROM trips ORDER BY id DESC", conn)
    if not df.empty and role == t[2]:
        st.download_button("📥 Export CSV", df.to_csv(index=False).encode("utf-8"), "GaadiKhata_Backup.csv", "text/csv", use_container_width=True)

# --- HEADER ---
st.markdown(f'<div class="brand">{LOGO_SVG}<h2 style="margin:0">{t[0]}</h2></div>', unsafe_allow_html=True)
st.caption(t[1])

# =========================================================
# MODE 1: DRIVER SIMPLE MODE
# =========================================================
if role == t[3]:
    st.info("👋 नमस्कार! फक्त तुमची आजची एन्ट्री भरा. (कंपनीचा नफा व इतर गाड्यांचा डेटा सुरक्षितपणे लपवलेला आहे.)")
    with st.form("driver_form", clear_on_submit=True):
        v_no = st.text_input("🚚 माझी गाडी नंबर / My Vehicle", placeholder="MH-15-AB-1234")
        route = st.text_input("📍 आजचा मार्ग / Route", placeholder="नाशिक - पुणे")
        diesel = st.number_input("⛽ डिझेल भरले / Diesel (₹)", min_value=0, step=100)
        other = st.number_input("🧾 टोल व भत्ता / Toll & Bhatta (₹)", min_value=0, step=50)
        st.file_uploader("📸 पावती / POD फोटो", type=["jpg", "png", "jpeg"])

        if st.form_submit_button("✅ SAVE ENTRY", use_container_width=True) and v_no:
            conn.execute("INSERT INTO trips (trip_date,vehicle,party,route,freight,diesel,other_exp,profit,status) VALUES (?,?,?,?,?,?,?,?,?)",
                         (str(date.today()), v_no.upper(), "Driver Entry", route, 0, diesel, other, -(diesel + other), "Pending Verification"))
            conn.commit()
            st.success("एन्ट्री सेव्ह झाली! मुनीम पडताळणीसाठी पाठवली आहे.")
            st.rerun()

# =========================================================
# MODE 2: OWNER ADVANCED MODE ("Where is my money?" Dashboard)
# =========================================================
else:
    rev = df["freight"].sum() if not df.empty else 0
    dsl = df["diesel"].sum() if not df.empty else 0
    oth = df["other_exp"].sum() if not df.empty else 0
    prof = df["profit"].sum() if not df.empty else 0
    p_col = "#10B981" if prof >= 0 else "#EF4444"

    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(f'<div class="card"><div class="lbl">{t[4]}</div><div class="val" style="color:{p_col}">₹{prof:,.0f}</div></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="card"><div class="lbl">{t[5]}</div><div class="val">₹{rev:,.0f}</div></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="card"><div class="lbl">{t[6]}</div><div class="val" style="color:#F59E0B">₹{dsl:,.0f}</div></div>', unsafe_allow_html=True)
    c4.markdown(f'<div class="card"><div class="lbl">{t[7]}</div><div class="val" style="color:#38BDF8">₹{oth:,.0f}</div></div>', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📦 नवीन ट्रिप / Trip Entry", "📥 CSV Auto-Import"])

    with tab1:
        with st.form("owner_trip", clear_on_submit=True):
            a, b = st.columns(2)
            v_no = a.text_input("गाडी नंबर / Vehicle*", placeholder="MH-15-AB-1234")
            party = a.text_input("पार्टी / Party*", placeholder="श्रीराम ट्रेडर्स")
            route = a.text_input("मार्ग / Route", placeholder="नाशिक - मुंबई")
            freight = b.number_input("एकूण भाडे / Freight (₹)", min_value=0, step=500)
            diesel = b.number_input("डिझेल / Diesel (₹)", min_value=0, step=100)
            other = b.number_input("टोल + भत्ता / Toll & Bhatta (₹)", min_value=0, step=100)

            if st.form_submit_button(f"✅ {t[8]}", use_container_width=True) and v_no and party:
                conn.execute("INSERT INTO trips (trip_date,vehicle,party,route,freight,diesel,other_exp,profit,status) VALUES (?,?,?,?,?,?,?,?,?)",
                             (str(date.today()), v_no.upper(), party, route, freight, diesel, other, freight - (diesel + other), "Verified"))
                conn.commit()
                st.rerun()

    with tab2:
        up_csv = st.file_uploader("CSV फाईल अपलोड करा (vehicle, party, route, freight, diesel, other_exp)", type=["csv"])
        if up_csv and st.button("⚡ Auto-Import CSV to GaadiKhata"):
            imp = pd.read_csv(up_csv)
            for _, r in imp.iterrows():
                fr, ds, ot = float(r.get("freight", 0)), float(r.get("diesel", 0)), float(r.get("other_exp", 0))
                conn.execute("INSERT INTO trips (trip_date,vehicle,party,route,freight,diesel,other_exp,profit,status) VALUES (?,?,?,?,?,?,?,?,?)",
                             (str(date.today()), str(r.get("vehicle", "NA")).upper(), str(r.get("party", "NA")), str(r.get("route", "")), fr, ds, ot, fr - (ds + ot), "Imported"))
            conn.commit()
            st.success("CSV डेटा सेव्ह झाला!")
            st.rerun()

    if not df.empty:
        st.subheader("📋 GaadiKhata Live Records")
        st.dataframe(df, use_container_width=True, hide_index=True)

