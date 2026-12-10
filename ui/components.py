import streamlit as st
from core.theme import BRAND="TransportKhata"\
from core.storage import query_df

def render_topbar():
    pend = query_df("SELECT COUNT(*) as c FROM trips WHERE sync_status='Pending'")["c"].iloc[0]
    badge = f'<span class="badge-pend">🟠 {pend} Pending Sync</span>' if pend > 0 else '<span class="badge-ok">🟢 Synced</span>'
    st.markdown(f"""
    <div class="topbar">
      <div><b style="font-size:21px;">🚛 {BRAND['name']}</b><br><span class="sub">{BRAND['tagline']}</span></div>
      {badge}
    </div>
    """, unsafe_allow_html=True)
    return pend
    
