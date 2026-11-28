import streamlit as st
from datetime import datetime
from core.storage import get_conn, query_df

def render_documents(tenant_id):
    st.markdown("### 📂 कागदपत्रे (Documents)")
    
    with st.form("doc_upload_form", clear_on_submit=True):
        doc_type = st.selectbox("कागदपत्राचा प्रकार", ["RC Book", "Insurance", "Permit", "Fitness", "LR / Bilty", "इतर"])
        veh_no = st.text_input("गाडी नंबर (ऐच्छिक)", placeholder="उदा. MH 12 AB 1234")
        uploaded_file = st.file_uploader("फाईल निवडा (PDF, JPG, PNG)", type=["pdf", "jpg", "jpeg", "png"])
        
        if st.form_submit_button("📤 अपलोड करा"):
            if uploaded_file is not None:
                conn = get_conn()
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS documents (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        tenant_id TEXT,
                        doc_type TEXT,
                        veh TEXT,
                        file_name TEXT,
                        uploaded_at TEXT
                    )
                """)
                now = datetime.now().strftime("%Y-%m-%d %H:%M")
                conn.execute(
                    "INSERT INTO documents (tenant_id, doc_type, veh, file_name, uploaded_at) VALUES (?, ?, ?, ?, ?)",
                    (tenant_id, doc_type, veh_no.upper(), uploaded_file.name, now)
                )
                conn.commit()
                st.success(f"✅ '{uploaded_file.name}' सेव्ह झाले!")
                st.rerun()
            else:
                st.error("⚠️ कृपया आधी फाईल निवडा.")

    try:
        df_docs = query_df("SELECT doc_type AS 'प्रकार', veh AS 'गाडी', file_name AS 'फाईल', uploaded_at AS 'तारीख' FROM documents WHERE tenant_id = ? ORDER BY id DESC", (tenant_id,))
        if not df_docs.empty:
            st.dataframe(df_docs, use_container_width=True, hide_index=True)
        else:
            st.info("अजून कोणतेही कागदपत्र अपलोड केलेले नाही.")
    except Exception:
        st.info("अजून कोणतेही कागदपत्र अपलोड केलेले नाही.")
