

import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Feature Insights | LoanGuard AI",
    page_icon="🔍",
    layout="wide"
)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load CSS
css_path = BASE_DIR / "assets" / "css" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )

# Hide default sidebar navigation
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

# Load trained model
MODEL_FILE = BASE_DIR / "models" / "loan_default_model.joblib"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_FILE)

try:
    model = load_model()
    classifier = model.named_steps["classifier"]
except Exception as error:
    st.error(f"Unable to load model: {error}")
    st.stop()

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
<div class="eyebrow">EXPLAINABLE ARTIFICIAL INTELLIGENCE</div>
<h1>Feature Insights</h1>
<p style="color:#C7B6BF;">
Explore the financial attributes used by Random Forest
to estimate serious credit delinquency risk.
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# Feature descriptions
feature_descriptions = {
    "RevolvingUtilizationOfUnsecuredLines":
        "Measures the proportion of available unsecured revolving credit being used.",

    "age":
        "Customer age in years.",

    "NumberOfTime30-59DaysPastDueNotWorse":
        "Number of times payments were 30–59 days overdue.",

    "DebtRatio":
        "Debt-related ratio representing the customer's financial obligations.",

    "MonthlyIncome":
        "Reported monthly income of the customer.",

    "NumberOfOpenCreditLinesAndLoans":
        "Number of open credit lines and loans.",

    "NumberOfTimes90DaysLate":
        "Number of times payments were 90 days or more overdue.",

    "NumberRealEstateLoansOrLines":
        "Number of real estate loans or credit lines.",

    "NumberOfTime60-89DaysPastDueNotWorse":
        "Number of times payments were 60–89 days overdue.",

    "NumberOfDependents":
        "Number of dependents reported by the customer."
}

# Feature importance
importance_values = classifier.feature_importances_
feature_names = [
    "RevolvingUtilizationOfUnsecuredLines",
    "age",
    "NumberOfTime30-59DaysPastDueNotWorse",
    "DebtRatio",
    "MonthlyIncome",
    "NumberOfOpenCreditLinesAndLoans",
    "NumberOfTimes90DaysLate",
    "NumberRealEstateLoansOrLines",
    "NumberOfTime60-89DaysPastDueNotWorse",
    "NumberOfDependents"
]

importance_df = pd.DataFrame({
    "Feature": feature_names,
    "Importance": importance_values
}).sort_values(
    by="Importance",
    ascending=False
).reset_index(drop=True)

importance_df["Importance (%)"] = (
    importance_df["Importance"] * 100
)

# Top metrics
st.subheader("📊 Feature Importance Overview")

col1, col2, col3 = st.columns(3)

metric_cards = [
    ("Total Features", f"{len(importance_df)}"),
    ("Most Influential Feature", str(importance_df.iloc[0]["Feature"])),
    ("Top Feature Importance", f"{importance_df.iloc[0]['Importance (%)']:.2f}%")
]

for col, (label, value) in zip([col1, col2, col3], metric_cards):
    with col:
        st.markdown(
            f"""
            <div class="lg-card" style="
                text-align:center;
                min-height:150px;
                display:flex;
                flex-direction:column;
                justify-content:center;
            ">
                <p style="
                    color:#D8BD91;
                    font-family:'Outfit',sans-serif;
                    font-size:14px;
                    font-weight:500;
                ">{label}</p>
                <h2 style="
                    color:#DB8384;
                    font-family:'Cormorant Garamond',serif;
                    font-size:25px;
                    overflow-wrap:anywhere;
                ">{value}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("---")

# Importance chart
st.subheader("🏆 Random Forest Feature Ranking")

st.markdown(
    """
    <p style="
        color: #C7B6BF;
        font-family: 'Outfit', sans-serif;
        font-size: 14px;
        line-height: 1.8;
    ">
    Higher importance indicates a greater contribution to the Random Forest model's overall split-based importance score.
    </p>
    """,
    unsafe_allow_html=True
)

fig = px.bar(
    importance_df.sort_values("Importance"),
    x="Importance (%)",
    y="Feature",
    orientation="h",
    text=importance_df.sort_values("Importance")["Importance (%)"].map(
        lambda value: f"{value:.2f}%"
    ),
    color="Importance (%)",
    color_continuous_scale=["#59404F", "#A85D70", "#D8BD91"]
)

fig.update_layout(
    height=520,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        family="Outfit",
        color="#F8F0ED"
    ),
    xaxis=dict(
        title="Importance (%)",
        title_font=dict(
            family="Outfit",
            size=14,
            color="#F8F0ED"
        ),
        tickfont=dict(
            family="Outfit",
            size=12,
            color="#F8F0ED"
        ),
        gridcolor="rgba(199,182,191,0.15)"
    ),
    yaxis=dict(
        title="",
        tickfont=dict(
            family="Outfit",
            size=12,
            color="#F8F0ED"
        ),
        automargin=True
    ),
    coloraxis_showscale=False,
    margin=dict(l=20, r=20, t=25, b=40)
)

fig.update_traces(
    textposition="outside",
    cliponaxis=False
)

st.plotly_chart(fig, use_container_width=True)



st.markdown("---")

# Top five features
st.subheader("✨ Top 5 Influential Features")

st.markdown("""
<style>
div[data-testid="stExpander"] summary p {
    color: #D8BD91 !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 600 !important;
}

div[data-testid="stExpander"] summary svg {
    color: #DB8384 !important;
}

div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p {
    color: #C7B6BF !important;
    font-family: 'Outfit', sans-serif !important;
    line-height: 1.8;
}
</style>
""", unsafe_allow_html=True)

top_five = importance_df.head(5)

for index, row in top_five.iterrows():
    feature = row["Feature"]

    with st.expander(
        f"{index + 1}. {feature} — {row['Importance (%)']:.2f}%"
    ):
        st.markdown(
            f'<p style="color:#C7B6BF; font-family:Outfit;">'
            f'{feature_descriptions.get(feature, "Financial feature used by the model.")}'
            f'</p>',
            unsafe_allow_html=True
        )

st.markdown("---")

# All feature descriptions
st.subheader("Understanding the Input Features")

for feature in feature_names:
    with st.expander(feature):
        st.write(feature_descriptions.get(feature, "Financial feature used by the model."))

st.markdown("---")

st.markdown("""
<div class="lg-card">
    <h3>🧠 Understanding Explainable AI</h3>
    <p style="color:#C7B6BF;line-height:1.8;">
        Feature importance helps explain which variables the
        Random Forest model relies on most when making predictions.
        These scores describe model behaviour and do not establish
        that a feature causes financial delinquency.
    </p>
</div>
""", unsafe_allow_html=True)


st.markdown(
    """
    <p style="
        color: #806477;
        font-family: 'Outfit', sans-serif;
        font-size: 13px;
        line-height: 1.8;
    ">
    Feature importance is calculated from the trained Random Forest model. Academic demonstration only.
    </p>
    """,
    unsafe_allow_html=True
)
