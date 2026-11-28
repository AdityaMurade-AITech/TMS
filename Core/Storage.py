import sqlite3
import json
import os
import pandas as pd

DB_PATH = "data/tms_modular.db"
OFFLINE_JSON = "data/tms_offline_data.json"

def get_conn():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
        mobile TEXT PRIMARY KEY, name TEXT, role TEXT, tenant_id TEXT, agency_name TEXT,
        fleet_tier TEXT, assigned_veh TEXT, terms_version TEXT, privacy_version TEXT, accepted_at TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS trips (
        id INTEGER PRIMARY KEY AUTOINCREMENT, tenant_id TEXT, inv TEXT, dt TEXT, veh TEXT, party TEXT,
        gstin TEXT, route TEXT, freight REAL, gst_type TEXT, gst_amt REAL, total REAL, paid REAL,
        due REAL, diesel REAL, other REAL, profit REAL, sync_status TEXT, pod_info TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS vehicles (
        tenant_id TEXT, veh TEXT PRIMARY KEY, ins TEXT, per TEXT, puc TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS salary (
        id INTEGER PRIMARY KEY AUTOINCREMENT, tenant_id TEXT, dt TEXT, name TEXT, amt REAL)""")

    # Demo Accounts: 9999999999 (Owner), 8888888888 (Munim), 7777777777 (Driver)
    c.execute("INSERT OR IGNORE INTO users VALUES ('9999999999','राजेश पाटील','Owner','A001','पाटील ट्रान्सपोर्ट','1–3 Trucks','','v1.0','v1.0','2026-11-28')")
    c.execute("INSERT OR IGNORE INTO users VALUES ('8888888888','सुरेश मुनीम','Munim','A001','पाटील ट्रान्सपोर्ट','1–3 Trucks','','v1.0','v1.0','2026-11-28')")
    c.execute("INSERT OR IGNORE INTO users VALUES ('7777777777','राजू ड्रायव्हर','Driver','A001','पाटील ट्रान्सपोर्ट','1–3 Trucks','MH-15-AB-1234','v1.0','v1.0','2026-11-28')")
    conn.commit()
    if not os.path.exists(OFFLINE_JSON):
        with open(OFFLINE_JSON, "w") as f:
            json.dump({"offline_queue": []}, f)

def query_df(sql, params=()):
    conn = get_conn()
    return pd.read_sql(sql, conn, params=params)
