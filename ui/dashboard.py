
import streamlit as st

def render_dashboard(user_data, metrics):
    # १. फक्त या ४ बॉक्ससाठी स्वतंत्र आणि स्पष्ट CSS (इतर ॲपवर परिणाम होणार नाही)
    st.markdown("""
    <style>
        .tms-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
            margin-top: 12px;
            margin-bottom: 18px;
        }
        .tms-card {
            padding: 14px 16px;
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: 0 2px 6px rgba(0,0,0,0.2);
        }
        .tms-card-label {
            font-size: 13px;
            font-weight: 600;
            color: #1e293b !important; /* गडद अक्षरे जेणेकरून स्पष्ट वाचता येतील */
            margin-bottom: 4px;
        }
        .tms-card-value {
            font-size: 20px;
            font-weight: 800;
            color: #0f172a !important;
        }
        .card-blue { background-color: #e0f2fe; }
        .card-yellow { background-color: #fef3c7; }
        .card-red { background-color: #fee2e2; }
        .card-green { background-color: #dcfce7; }
    </style>
    """, unsafe_allow_html=True)

    # २. वरचा TMS थीम बार परत आणला
    st.markdown("""
    <div style="display:flex; justify-content:space-between; align-items:center; padding: 8px 0; border-bottom: 1px solid #333;">
        <div>
            <h3 style="margin:0;">🚛 TMS</h3>
            <small style="color:#9ca3af;">Smart Transport & Profit Khata</small>
        </div>
        <span style="background:#064e3b; color:#34d399; padding:4px 10px; border-radius:20px; font-size:12px;">🟢 Synced</span>
    </div>
    """, unsafe_allow_html=True)

    # ३. ओनर प्रोफाइल, सेटिंग्ज आणि लॉगआउट (मुख्य स्क्रीनवर गर्दी न करता)
    col_owner, col_menu = st.columns([3, 1])
    with col_owner:
        st.markdown(f"**👑 मालक — {user_data.get('owner_name', 'Krushna Dengale')}**")
        st.caption(f"{user_data.get('agency_name', 'Swego inte')} ({user_data.get('truck_no', 'T-8751')})")
    
    with col_menu:
        # Popover मुळे मुख्य स्क्रीनवर मोठी बटणे दिसणार नाहीत
        with st.popover("👤 प्रोफाइल"):
            st.markdown("### मालकाची माहिती")
            st.write(f"**नाव:** {user_data.get('owner_name', 'Krushna Dengale')}")
            st.write(f"**एजन्सी:** {user_data.get('agency_name', 'Swego inte')}")
            st.write(f"**मोबाईल:** {user_data.get('phone', '+91 8208475090')}")
            st.divider()
            
            # सेटिंग्ज आणि थीम टॉगल
            st.markdown("#### ⚙️ सेटिंग्ज")
            dark_mode = st.toggle("डार्क मोड (Dark Mode)", value=st.session_state.get("dark_mode", True))
            st.session_state.dark_mode = dark_mode
            
            st.divider()
            if st.button("🚪 बाहेर पडा (Logout)", use_container_width=True):
                st.session_state.clear()
                st.rerun()

    # ४. खरा निव्वळ नफा (Net Profit)
    st.markdown(f"""
    <div style="margin-top: 10px;">
        <span style="font-size:13px; color:#9ca3af;">खरा निव्वळ नफा (Actual Net Profit)</span>
        <h1 style="margin:0; font-size:32px;">₹ {metrics.get('net_profit', 0)}</h1>
    </div>
    """, unsafe_allow_html=True)

    . 2x2 ग्रिडमधील ४ स्पष्ट बॉक्स
    st.markdown(f"""
    <div class="tms-grid">
        <div class="tms-card card-blue">
            <div class="tms-card-label">एकूण भाडे (Total Freight)</div>
            <div class="tms-card-value">₹ {metrics.get('total_freight', 0)}</div>
        </div>
        <div class="tms-card card-yellow">
            <div class="tms-card-label">येणे बाकी (उधारी)</div>
            <div class="tms-card-value">₹ {metrics.get('due_udhaar', 0)}</div>
        </div>
        <div class="tms-card card-red">
            <div class="tms-card-label">डिझेल + इतर खर्च</div>
            <div class="tms-card-value">₹ {metrics.get('fuel_other_exp', 0)}</div>
        </div>
        <div class="tms-card card-green">
            <div class="tms-card-label">पगार खर्च (Salary Paid)</div>
            <div class="tms-card-value">₹ {metrics.get('salary_paid', 0)}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
