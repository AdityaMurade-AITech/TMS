from datetime import datetime
from core.storage import get_conn, query_df

CURRENT_TERMS_VER = "v1.0"
CURRENT_PRIVACY_VER = "v1.0"

def get_user_by_mobile(mobile):
    df = query_df("SELECT * FROM users WHERE mobile=?", (mobile,))
    return df.iloc[0].to_dict() if not df.empty else None

def register_new_agency(mobile, owner_name, agency_name, fleet_tier):
    conn = get_conn()
    t_id = f"T-{mobile[-4:]}"
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.execute("INSERT INTO users VALUES (?,?,?,?,?,?,?,?,?,?)",
                 (mobile, owner_name, "Owner", t_id, agency_name, fleet_tier, "", CURRENT_TERMS_VER, CURRENT_PRIVACY_VER, now))
    conn.commit()
    return get_user_by_mobile(mobile)
  
