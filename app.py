
import plotly.graph_objects as go
import streamlit as st
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="LoanGuard AI | Smart Credit Risk Analytics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- LOAD CSS ----------------

BASE_DIR = Path(__file__).resolve().parent

css_path = BASE_DIR / "assets" / "css" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}

/* Hero panel */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #806477 !important;
}

/* Hero buttons */
.stButton > button {
    background: linear-gradient(120deg, #A85D70, #C47783) !important;
    color: #FFF8F5 !important;
    border: 1px solid #D8BD91 !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #C47783, #D8BD91) !important;
    color: #191521 !important;
    border-color: #E5BDAF !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <h3 style="color:#DB8384;">🛡️ LoanGuard AI</h3>
    <p style="color:#C7B6BF;">Intelligent Risk Analytics</p>
    <hr style="border-color:#59404F;">
    """, unsafe_allow_html=True)

    st.markdown("### NAVIGATION")

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Dashboard.py", label="Dashboard", icon="📊")
    st.page_link("pages/2_AI_Prediction.py", label="AI Prediction", icon="🤖")
    st.page_link("pages/3_Model_Performance.py", label="Model Performance", icon="📈")
    st.page_link("pages/4_Feature_Insights.py", label="Feature Insights", icon="🔍")
    st.page_link("pages/5_About_Project.py", label="About Project", icon="ℹ️")

    st.markdown("---")
    st.caption("Powered by Machine Learning")
    st.caption("© 2026 LoanGuard AI")


# ==================================================
# PREMIUM HERO SECTION
# ==================================================

with st.container(border=True):

    left, right = st.columns([1.5, 1], gap="large")

    # LEFT SIDE

    with left:

        st.markdown(
            '<p class="eyebrow">✦ NEXT GENERATION FINANCIAL INTELLIGENCE</p>',
            unsafe_allow_html=True
        )

        st.markdown("""
        <h1 style="
            font-family:'Cormorant Garamond', serif;
            font-size:58px;
            font-weight:600;
            line-height:1.05;
            color:#F8F0ED;
            margin:15px 0;
            letter-spacing:-1px;
        ">
            Smarter Lending.<br>
            <span style="
                color:#DB8384;
                font-style:italic;
            ">Safer Decisions.</span>
        </h1>
        """, unsafe_allow_html=True)

        st.markdown("""
        <p style="
            font-family:'Outfit', sans-serif;
            font-size:16px;
            line-height:1.9;
            color:#C7B6BF;
            max-width:550px;
        ">
            Empower financial risk analysis with intelligent
            machine learning. Analyze customer financial profiles,
            understand credit risk and explore data-driven
            delinquency predictions.
        </p>
        """, unsafe_allow_html=True)

        st.write("")

        tag1, tag2, tag3 = st.columns(3)

with tag1:
    st.markdown(
        '<p style="color:#D8BD91;font-weight:600;">✦ AI Powered</p>',
        unsafe_allow_html=True
    )

with tag2:
    st.markdown(
        '<p style="color:#DB8384;font-weight:600;">📊 Risk Analytics</p>',
        unsafe_allow_html=True
    )

with tag3:
    st.markdown(
        '<p style="color:#E5BDAF;font-weight:600;">🛡️ Smart Insights</p>',
        unsafe_allow_html=True
    )

    # RIGHT SIDE - AI GRAPHIC

    with right:

        st.markdown("""
        <div style="
            background:linear-gradient(145deg,#302437,#191521);
            border:1px solid #806477;
            border-radius:22px;
            padding:20px;
            text-align:center;
            margin-top:20px;
            box-shadow:0 10px 35px #00000030;
        ">
            <p style="
                color:#D8BD91;
                font-size:12px;
                font-weight:700;
                letter-spacing:2px;
                font-family:'Outfit',sans-serif;
            ">AI RISK INTELLIGENCE</p>
        </div>
        """, unsafe_allow_html=True)

        fig = go.Figure(data=[
            go.Pie(
                labels=["Lower Risk", "Higher Risk"],
                values=[62, 38],
                hole=0.76,
                marker=dict(
                    colors=["#C47783", "#D8BD91"],
                    line=dict(color="#191521", width=5)
                ),
                textinfo="none",
                hovertemplate="%{label}<extra></extra>"
            )
        ])

        fig.update_layout(
            annotations=[dict(
                text="<b>AI</b><br><span style='font-size:11px'>INSIGHTS</span>",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(
                    size=25,
                    color="#F8F0ED",
                    family="Outfit"
                )
            )],
            showlegend=True,
            legend=dict(
                orientation="h",
                y=-0.12,
                font=dict(
                    color="#F8F0ED",
                    size=11,
                    family="Outfit"
                )
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=10, b=35, l=5, r=5),
            height=270
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )
st.markdown(
    '<p style="color:#C7B6BF; font-size:13px; font-family:Outfit; text-align:center;">AI-powered loan default risk predictions using the trained machine learning model.</p>',
    unsafe_allow_html=True
)


# ---------------- ACTION BUTTONS ----------------

st.write("")

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "🤖 Explore AI Prediction",
        use_container_width=True
    ):
        st.switch_page("pages/2_AI_Prediction.py")

with col2:
    if st.button(
        "📊 View Analytics Dashboard",
        use_container_width=True
    ):
        st.switch_page("pages/1_Dashboard.py")


st.markdown("---")


# ---------------- FEATURE CARDS ----------------

st.markdown("""
<div class="eyebrow">WHAT LOANGUARD OFFERS</div>
<h2 style="
    font-family:'Cormorant Garamond',serif;
    font-size:36px;
    color:#F8F0ED;
">
    Intelligent Risk Assessment
</h2>
<p style="color:#C7B6BF;">
    Powerful tools to understand customer credit risk.
</p>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

features = [
    (
        "🤖",
        "AI Risk Prediction",
        "Analyze financial profiles and estimate serious delinquency risk using trained ML models."
    ),
    (
        "📊",
        "Advanced Analytics",
        "Explore customer income, credit history and financial patterns."
    ),
    (
        "🧠",
        "Model Intelligence",
        "Compare Logistic Regression and Random Forest performance."
    )
]

for col, feature in zip([c1, c2, c3], features):

    with col:

        st.markdown(
            f"""
            <div class="lg-card" style="min-height:190px;">
                <div style="font-size:35px;">{feature[0]}</div>
                <h3 style="
                    font-family:'Cormorant Garamond',serif;
                    font-size:23px;
                    color:#DB8384;
                ">{feature[1]}</h3>
                <p style="
                    color:#C7B6BF;
                    font-size:14px;
                    line-height:1.7;
                ">
                    {feature[2]}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


st.markdown("---")


# ---------------- WORKFLOW ----------------

st.markdown("""
<div class="eyebrow">HOW IT WORKS</div>
<h2 style="
    font-family:'Cormorant Garamond',serif;
    font-size:36px;
    color:#F8F0ED;
">
    From Data to Intelligence
</h2>
""", unsafe_allow_html=True)

w1, w2, w3, w4 = st.columns(4)

workflow = [
    ("01", "Customer Data", "Collect financial information"),
    ("02", "Data Analysis", "Process and understand data"),
    ("03", "ML Prediction", "Estimate delinquency probability"),
    ("04", "Risk Insights", "Explore model performance")
]

for col, item in zip([w1, w2, w3, w4], workflow):

    with col:

        st.markdown(
            f"""
            <div class="lg-card">
                <div class="eyebrow">{item[0]}</div>
                <h3 style="
                    font-family:'Cormorant Garamond',serif;
                    font-size:21px;
                    color:#DB8384;
                ">{item[1]}</h3>
                <p style="
                    color:#C7B6BF;
                    font-size:13px;
                ">
                    {item[2]}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


st.markdown("---")


# ---------------- FOOTER ----------------

st.markdown(
    """
    <div style="text-align:center; padding:35px 20px;">
        <h2 style="
            color:#DB8384;
            font-family:'Cormorant Garamond',serif;
        ">
            Intelligence That Builds Confidence.
        </h2>
        <p style="color:#C7B6BF;">
            An academic machine learning project by Kumudini Nimje.
        </p>
        <p style="color:#806477;font-size:12px;">
            LoanGuard AI · Digital Earn Solutions · 2026
        </p>
    </div>
    """,
    unsafe_allow_html=True
)