import streamlit as st
import pandas as pd
import joblib

# ======================================================
# LOAD MODEL
# ======================================================
model = joblib.load("model.pkl")

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="Online Shopper AI Predictor",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================================================
# ULTRA PREMIUM CSS (Dropdown Fixed)
# ======================================================
st.markdown("""
<style>

/* ================= GLOBAL ================= */
.stApp {
    background:
        radial-gradient(circle at top left, rgba(139,92,246,0.18), transparent 28%),
        radial-gradient(circle at top right, rgba(236,72,153,0.16), transparent 25%),
        radial-gradient(circle at bottom right, rgba(59,130,246,0.16), transparent 28%),
        linear-gradient(135deg,#020617,#081229,#0b1120,#111827);
    color: white;
}

/* Main container */
.block-container {
    padding-top: 1.5rem;
    max-width: 1450px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#060b16,#0f172a);
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Headings */
.main-title {
    text-align:center;
    font-size:48px;
    font-weight:900;
    background: linear-gradient(90deg,#38bdf8,#8b5cf6,#ec4899);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
    margin-bottom:0;
}

.sub-title {
    text-align:center;
    color:#cbd5e1 !important;
    font-size:18px;
    margin-bottom:25px;
}

h1,h2,h3 {
    background: linear-gradient(90deg,#38bdf8,#8b5cf6,#ec4899);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

/* Labels */
label {
    color:#fbbf24 !important;
    font-weight:700 !important;
    font-size:15px !important;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.10);
    border-radius:20px;
    padding:20px;
    box-shadow:0 10px 35px rgba(0,0,0,0.35);
    backdrop-filter: blur(10px);
}

/* Inputs */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background: rgba(15,23,42,0.88) !important;
    color: white !important;
    border:1px solid rgba(255,255,255,0.10) !important;
    border-radius:14px !important;
}

/* Text inside input */
input {
    color:white !important;
    font-weight:700 !important;
}

/* Dropdown menu popup */
ul, li {
    background:#0f172a !important;
    color:white !important;
}

/* BaseWeb dropdown menu */
div[role="listbox"] {
    background:#0f172a !important;
    color:white !important;
    border:1px solid #334155 !important;
}

div[role="option"] {
    background:#0f172a !important;
    color:white !important;
}

div[role="option"]:hover {
    background:#1e293b !important;
    color:#38bdf8 !important;
}

/* Selected option */
div[aria-selected="true"] {
    background:#334155 !important;
    color:#f472b6 !important;
}

/* Button */
.stButton > button {
    width:100%;
    height:3.4em;
    border:none;
    border-radius:16px;
    font-size:18px;
    font-weight:800;
    color:white;
    background: linear-gradient(90deg,#8b5cf6,#ec4899);
    box-shadow:0 0 20px rgba(236,72,153,0.35);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow:0 0 25px rgba(139,92,246,0.55);
}

/* Result Cards */
.green {
    background:linear-gradient(135deg,#052e16,#166534);
    color:#bbf7d0;
    padding:25px;
    border-radius:18px;
    text-align:center;
    font-size:28px;
    font-weight:900;
}

.red {
    background:linear-gradient(135deg,#7f1d1d,#991b1b);
    color:#fecaca;
    padding:25px;
    border-radius:18px;
    text-align:center;
    font-size:28px;
    font-weight:900;
}

.blue {
    background:linear-gradient(135deg,#1e3a8a,#312e81);
    color:#dbeafe;
    padding:25px;
    border-radius:18px;
    text-align:center;
    font-size:28px;
    font-weight:900;
}

/* Footer */
.footer {
    text-align:center;
    color:#94a3b8 !important;
    margin-top:20px;
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# HEADER
# ======================================================
st.markdown("<div class='main-title'>🛒 Online Shopper AI Predictor</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Predict customer purchase intention with an intelligent ML-powered dashboard</div>", unsafe_allow_html=True)

# ======================================================
# INPUTS
# ======================================================
st.markdown("## 📋 Enter Customer Session Details")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("## 🧾 Engagement")
    Administrative = st.number_input("Administrative Pages", 0, 50, 3)
    Administrative_Duration = st.number_input("Administrative Duration", 0.0, 5000.0, 45.0)
    Informational = st.number_input("Informational Pages", 0, 50, 1)
    Informational_Duration = st.number_input("Informational Duration", 0.0, 5000.0, 20.0)
    Weekend = st.selectbox("Weekend", [True, False])
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("## 🛍 Product Behavior")
    ProductRelated = st.number_input("Product Related Pages", 0, 1000, 35)
    ProductRelated_Duration = st.number_input("Product Related Duration", 0.0, 50000.0, 850.0)
    BounceRates = st.number_input("Bounce Rates", 0.0, 1.0, 0.0100, format="%.4f")
    ExitRates = st.number_input("Exit Rates", 0.0, 1.0, 0.0300, format="%.4f")
    PageValues = st.number_input("Page Values", 0.0, 500.0, 25.0)
    st.markdown("</div>", unsafe_allow_html=True)

with c3:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("## 🌐 Visitor Details")
    SpecialDay = st.slider("Special Day", 0.0, 1.0, 0.0)
    Month = st.selectbox("Month", ['Feb','Mar','May','June','Jul','Aug','Sep','Oct','Nov','Dec'], index=8)
    Browser = st.selectbox("Browser", list(range(1,14)), index=1)
    TrafficType = st.selectbox("Traffic Type", list(range(1,21)), index=2)
    VisitorType = st.selectbox("Visitor Type", ['Returning_Visitor','New_Visitor','Other'])
    st.markdown("</div>", unsafe_allow_html=True)

# ======================================================
# DATAFRAME
# ======================================================
input_data = pd.DataFrame({
    'Administrative':[Administrative],
    'Administrative_Duration':[Administrative_Duration],
    'Informational':[Informational],
    'Informational_Duration':[Informational_Duration],
    'ProductRelated':[ProductRelated],
    'ProductRelated_Duration':[ProductRelated_Duration],
    'BounceRates':[BounceRates],
    'ExitRates':[ExitRates],
    'PageValues':[PageValues],
    'SpecialDay':[SpecialDay],
    'Month':[Month],
    'Browser':[Browser],
    'TrafficType':[TrafficType],
    'VisitorType':[VisitorType],
    'Weekend':[Weekend]
})

# ======================================================
# PREDICT
# ======================================================
if st.button("🚀 Predict Purchase Intention"):
    pred = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1]

    st.markdown("## 📌 Prediction Result")
    r1, r2 = st.columns(2)

    with r1:
        if pred == 1:
            st.markdown("<div class='green'>✅ Likely to Purchase</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='red'>❌ Not Likely to Purchase</div>", unsafe_allow_html=True)

    with r2:
        st.markdown(f"<div class='blue'>📈 Probability<br>{prob:.2%}</div>", unsafe_allow_html=True)

    st.progress(float(prob))

    with st.expander("🔍 View Input Data"):
        st.dataframe(input_data, use_container_width=True)

# ======================================================
# FOOTER
# ======================================================
st.markdown("---")
st.markdown("<div class='footer'>Built with Streamlit • XGBoost • Beautiful Premium Dashboard</div>", unsafe_allow_html=True)