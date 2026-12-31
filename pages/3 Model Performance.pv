import plotly.graph_objects as go
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Model Performance | LoanGuard AI",
    page_icon="📊",
    layout="wide"
)

# Load CSS
BASE_DIR = Path(__file__).resolve().parent.parent
css_path = BASE_DIR / "assets" / "css" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )
st.markdown(
    """
    <style>
    [data-testid="stSidebarNav"] {
        display: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)
# Sidebar
with st.sidebar:
    st.markdown("""
    <h3 style="
        color:#DB8384;
        font-family:'Cormorant Garamond',serif;
        font-size:25px;
    ">🛡️ LoanGuard AI</h3>

    <p style="
        color:#C7B6BF;
        font-family:'Outfit',sans-serif;
        font-size:13px;
    ">Intelligent Risk Analytics</p>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <style>
    [data-testid="stSidebar"] [data-testid="stPageLink"] a {
        color: #D8BD91 !important;
        font-family: 'Outfit', sans-serif !important;
    }

    [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
        color: #DB8384 !important;
        background-color: #302437 !important;
    }

    [data-testid="stSidebar"] [data-testid="stPageLink"] svg {
        color: #DB8384 !important;
        fill: none !important;
    }
    </style>
    """, unsafe_allow_html=True)

    st.page_link("app.py", label="Home", icon="🏠")
    st.page_link("pages/1_Dashboard.py", label="Dashboard", icon="📊")
    st.page_link("pages/2_AI_Prediction.py", label="AI Prediction", icon="🤖")
    st.page_link("pages/3_Model_Performance.py", label="Model Performance", icon="📈")
    st.page_link("pages/4_Feature_Insights.py", label="Feature Insights", icon="🔍")
    st.page_link("pages/5_About_Project.py", label="About Project", icon="ℹ️")

# Page heading
st.markdown("""
<div class="eyebrow">MODEL EVALUATION & ANALYTICS</div>
<h1>Model Performance</h1>
<p style="color:#C7B6BF;">
Compare machine learning algorithms using classification metrics
and detailed evaluation results.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# Actual evaluation results
models = {
    "Logistic Regression": {
        "accuracy": 0.86,
        "precision": 0.26,
        "recall": 0.62,
        "f1": 0.37,
        "roc_auc": 0.8205,
        "confusion": [[24398, 3597], [752, 1253]]
    },
    "Random Forest": {
        "accuracy": 0.84,
        "precision": 0.25,
        "recall": 0.69,
        "f1": 0.37,
        "roc_auc": 0.8628,
        "confusion": [[23871, 4124], [622, 1383]]
    }
}

st.subheader("🏆 Model Comparison")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="lg-card">
        <h3>Logistic Regression</h3>
        <p style="color:#C7B6BF;">Baseline classification algorithm</p>
        <h2 style="color:#D8BD91;">0.8205</h2>
        <p style="color:#D8BD91; font-family:'Outfit', sans-serif; font-size:14px;">
    ROC-AUC Score
</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="lg-card">
        <h3>Random Forest</h3>
        <p style="color:#C7B6BF;">Ensemble learning algorithm</p>
        <h2 style="color:#DB8384;">0.8628</h2>
        <p style="color:#D8BD91; font-family:'Outfit', sans-serif; font-size:14px;">
    ROC-AUC Score
</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Metric comparison
st.subheader("📈 Performance Metrics")

metric_data = pd.DataFrame({
    "Metric": ["Accuracy", "Precision", "Recall", "F1 Score", "ROC-AUC"],
    "Logistic Regression": [0.86, 0.26, 0.62, 0.37, 0.8205],
    "Random Forest": [0.84, 0.25, 0.69, 0.37, 0.8628]
})

st.dataframe(
    metric_data.style.format({
        "Logistic Regression": "{:.2%}",
        "Random Forest": "{:.2%}"
    }),
    use_container_width=True,
    hide_index=True
)

st.markdown(
    """
    <p style="
        color: #F8F0ED;
        font-family: 'Outfit', sans-serif;
        font-size: 13px;
        line-height: 1.8;
    ">
    Precision, recall and F1-score refer to class 1 (serious delinquency). Accuracy is overall accuracy.
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("#### Visual Model Comparison")

chart_data = metric_data.set_index("Metric")


fig = go.Figure()

fig.add_trace(go.Bar(
    name="Logistic Regression",
    x=chart_data.index,
    y=chart_data["Logistic Regression"],
    marker_color="#D8BD91"
))

fig.add_trace(go.Bar(
    name="Random Forest",
    x=chart_data.index,
    y=chart_data["Random Forest"],
    marker_color="#DB8384"
))

fig.update_layout(
    barmode="group",
    height=430,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",

    font=dict(
        family="Outfit",
        color="#F8F0ED",
        size=13
    ),

    legend=dict(
        font=dict(
            family="Outfit",
            size=13,
            color="#F8F0ED"
        )
    ),

    yaxis=dict(
        title="Score",
        title_font=dict(color="#F8F0ED"),
        tickfont=dict(color="#F8F0ED"),
        range=[0, 1],
        gridcolor="rgba(199,182,191,0.15)",
        tickformat=".0%"
    ),

    xaxis=dict(
        title="Evaluation Metrics",
        title_font=dict(color="#F8F0ED"),
        tickfont=dict(color="#F8F0ED")
    ),

    margin=dict(l=20, r=20, t=60, b=40)
)

st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Confusion matrices
st.subheader("🔍 Confusion Matrix Analysis")

st.markdown(
    '<p style="color:#D8BD91; font-family:Outfit; font-weight:600;">Select Model</p>',
    unsafe_allow_html=True
)

selected_model = st.selectbox(
    "",
    ["Logistic Regression", "Random Forest"],
    label_visibility="collapsed"
)

matrix = models[selected_model]["confusion"]

confusion_df = pd.DataFrame(
    matrix,
    index=["Actual: No Delinquency", "Actual: Delinquency"],
    columns=["Predicted: No Delinquency", "Predicted: Delinquency"]
)

st.markdown(
    f"""
    <h3 style="
        color: #DB8384;
        font-family: 'Cormorant Garamond', serif;
        font-size: 27px;
        font-weight: 600;
    ">
        {selected_model} — Confusion Matrix
    </h3>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<style>
.metric-table {
    width: 100%;
    border-collapse: collapse;
    background: #302437;
    color: #F8F0ED;
    font-family: 'Outfit', sans-serif;
}
.metric-table th {
    background: #59404F;
    color: #D8BD91;
    padding: 14px;
    text-align: left;
}
.metric-table td {
    padding: 13px;
    border-bottom: 1px solid #59404F;
    color: #F8F0ED;
}
.metric-table td:nth-child(n+2) {
    color: #DB8384;
    font-weight: 600;
}
.metric-table tr:hover {
    background: #403044;
}
</style>
""", unsafe_allow_html=True)

display_data = metric_data.copy()
display_data["Logistic Regression"] = display_data["Logistic Regression"].map("{:.2%}".format)
display_data["Random Forest"] = display_data["Random Forest"].map("{:.2%}".format)

st.markdown(
    display_data.to_html(index=False, classes="metric-table", border=0),
    unsafe_allow_html=True
)
tn, fp = matrix[0]
fn, tp = matrix[1]

c1, c2, c3, c4 = st.columns(4)

metric_values = [
    ("True Negatives", tn),
    ("False Positives", fp),
    ("False Negatives", fn),
    ("True Positives", tp)
]

for col, (label, value) in zip([c1, c2, c3, c4], metric_values):
    with col:
        st.markdown(
            f"""
            <div style="
                background: linear-gradient(145deg, #302437, #191521);
                border: 1px solid #806477;
                border-radius: 15px;
                padding: 20px;
                text-align: center;
            ">
                <p style="
                    color: #D8BD91;
                    font-family: Outfit;
                    font-size: 14px;
                ">{label}</p>
                <h2 style="
                    color: #DB8384;
                    font-family: 'Cormorant Garamond', serif;
                    font-size: 34px;
                ">{value:,}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("""
<div class="lg-card">
    <h3>Understanding the Results</h3>
    <p style="color:#C7B6BF;line-height:1.8;">
        <b>True Negative:</b> Correctly identified customers without
        serious delinquency.<br><br>
        <b>False Positive:</b> Customers predicted as delinquent
        who did not experience serious delinquency.<br><br>
        <b>False Negative:</b> Customers who experienced serious
        delinquency but were not identified by the model.<br><br>
        <b>True Positive:</b> Correctly identified customers who
        experienced serious delinquency.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Model interpretation
st.subheader("💡 Key Performance Insights")

st.markdown("""
<div class="lg-card">
    <h3>Random Forest</h3>
    <p style="color:#C7B6BF;line-height:1.8;">
        Random Forest achieved a higher ROC-AUC score of 0.8628
        compared with 0.8205 for Logistic Regression. It also
        identified more serious delinquency cases, with a recall
        of 69% compared with 62%.
    </p>
    <h3>Logistic Regression</h3>
    <p style="color:#C7B6BF;line-height:1.8;">
        Logistic Regression achieved higher overall accuracy
        (86% versus 84%) and slightly higher precision for
        the delinquency class (26% versus 25%).
    </p>
    <h3>Important Observation</h3>
    <p style="color:#C7B6BF;line-height:1.8;">
        Both models have relatively low precision for serious
        delinquency. This means many customers flagged by the
        models were not actually delinquent. Further threshold
        tuning and evaluation are needed.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

st.caption(
    "Evaluation based on a stratified 80:20 train-test split "
    "of 150,000 records. Metrics are rounded. "
    "Academic demonstration only."
)
