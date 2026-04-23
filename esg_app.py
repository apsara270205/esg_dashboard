import streamlit as st
import plotly.graph_objects as go
import numpy as np

# ── PAGE CONFIG ──
st.set_page_config(page_title="ESG Dashboard", layout="wide")

# ── 🎨 PASTEL BACKGROUND ──
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f0fdf4 0%, #ecfeff 50%, #fef9c3 100%);
}
[data-testid="metric-container"] {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

# ── MODEL COEFFICIENTS ──
INTERCEPT = 0.05
B_ESG     = 0.0015
B_ROE     = 0.002
B_REV     = 0.02
B_DE      = -0.015

# ── SECTOR IMPACT ──
sector_impact = {
    "IT": 0.02,
    "Banking": 0.01,
    "Manufacturing": 0.008,
    "FMCG": 0.012,
    "Automobile": 0.009
}

# ── SAMPLE DATA ──
sample_esg = [79,82,67,78,91,72,55,68,45,81,28,33,88,76,62,47,54,39,85,70,58,43,66,77,50,92,61,84,36,73]
sample_ret = [-0.15,-0.25,-0.31,-0.09,0.02,0.18,-0.08,0.09,-0.19,0.31,
              -0.27,-0.21,0.39,0.15,0.02,0.09,-0.13,-0.15,0.23,0.06,
              -0.04,-0.11,0.14,0.21,-0.06,0.27,0.03,0.18,-0.18,0.11]

# ── SIDEBAR ──
st.sidebar.title("🌿 ESG Analyzer")

esg_score = st.sidebar.slider("ESG Score", 0, 100, 50)
roe = st.sidebar.number_input("ROE (%)", value=10.0)
rev_growth = st.sidebar.number_input("Revenue Growth (%)", value=5.0)
de_ratio = st.sidebar.number_input("Debt to Equity Ratio", value=1.0)

sector = st.sidebar.selectbox(
    "Select Sector",
    ["IT", "Banking", "Manufacturing", "FMCG", "Automobile"]
)

analyze = st.sidebar.button("📊 Analyze")

# ── RUN ONLY AFTER CLICK ──
if analyze:

    sector_effect = sector_impact[sector]

    # ── PREDICTION ──
    predicted_return = (
        INTERCEPT
        + B_ESG * esg_score
        + B_ROE * (roe / 100)
        + B_REV * (rev_growth / 100)
        + B_DE * de_ratio
        + sector_effect
    )

    ret_pct = predicted_return * 100
    ret_pct = np.clip(ret_pct, -50, 50)

    # ── TITLE ──
    st.title("🌿 ESG Investment Dashboard")
    st.write("Analyze ESG impact on stock returns with sector insights")

    # ── KPI CARDS ──
    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("📈 Return (%)", f"{ret_pct:.2f}")
    col2.metric("🌱 ESG Score", esg_score)
    col3.metric("💰 ROE (%)", f"{roe:.2f}")
    col4.metric("🏦 D/E Ratio", f"{de_ratio:.2f}")
    col5.metric("🏭 Sector", sector)

    # ── SIGNAL ──
    st.subheader("📊 Investment Signal")

    if ret_pct > 8:
        st.success("🟢 Strong Buy")
    elif ret_pct > 2:
        st.info("🟡 Moderate / Hold")
    else:
        st.error("🔴 Avoid")

    # ── ESG VS RETURN CHART ──
    st.subheader("📉 ESG vs Return")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=sample_esg,
        y=[r*100 for r in sample_ret],
        mode='markers',
        marker=dict(size=8, color="#3b82f6"),
        name="Companies"
    ))

    fig.add_trace(go.Scatter(
        x=[esg_score],
        y=[ret_pct],
        mode='markers',
        marker=dict(size=14, symbol="triangle-up", color="black"),
        name="Your Company"
    ))

    z = np.polyfit(sample_esg, [r*100 for r in sample_ret], 1)
    x_line = np.array([0,100])
    y_line = z[0]*x_line + z[1]

    fig.add_trace(go.Scatter(
        x=x_line,
        y=y_line,
        mode='lines',
        name='Trend'
    ))

    st.plotly_chart(fig, use_container_width=True)

    # ── DONUT CHART ──
    st.subheader("🧩 Factor Contribution")

    fig2 = go.Figure(go.Pie(
        labels=["ESG","ROE","Growth","Debt"],
        values=[40,25,20,15],
        hole=0.5
    ))

    st.plotly_chart(fig2, use_container_width=True)

    # ── INSIGHTS ──
    st.subheader("💡 Key Insights")

    if esg_score > 70:
        st.write("🌱 Strong ESG performance → attractive for long-term investors")
    elif esg_score > 40:
        st.write("⚖️ Moderate ESG → stable but improvement needed")
    else:
        st.write("🚨 Weak ESG → risk factor")

    if roe > 15:
        st.write("💰 Strong profitability → efficient equity usage")

    if rev_growth > 10:
        st.write("📈 Strong growth → good future potential")

    if de_ratio > 2:
        st.write("⚠️ High financial risk due to debt")

    # ── SECTOR INSIGHTS ──
    if sector == "IT":
        st.write("💻 IT sector benefits strongly from ESG and innovation-driven growth")

    elif sector == "Banking":
        st.write("🏦 Banking sector is sensitive to financial risk and debt levels")

    elif sector == "Manufacturing":
        st.write("🏭 Manufacturing depends on efficiency and cost control")

    elif sector == "FMCG":
        st.write("🛒 FMCG offers stable returns with consistent demand")

    elif sector == "Automobile":
        st.write("🚗 Automobile sector is cyclical and affected by economic conditions")

    # ── FINAL RECOMMENDATION ──
    st.subheader("📌 Final Recommendation")

    if ret_pct > 8:
        st.success("✅ Recommended for Investment")
    elif ret_pct > 2:
        st.info("⚠️ Consider with caution")
    else:
        st.error("❌ Not Recommended")