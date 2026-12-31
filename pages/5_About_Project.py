
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="About Project | LoanGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Load custom CSS
BASE_DIR = Path(__file__).resolve().parent.parent
css_path = BASE_DIR / "assets" / "css" / "style.css"

if css_path.exists():
    st.markdown(
        f"<style>{css_path.read_text()}</style>",
        unsafe_allow_html=True
    )

# Hide default Streamlit navigation
st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
/* Sidebar minimize / expand controls */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    color: #D8BD91 !important;
}

[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarCollapsedControl"] svg {
    fill: #D8BD91 !important;
    color: #D8BD91 !important;
}
.about-hero {
    padding: 42px 38px;
    border-radius: 18px;
    background: linear-gradient(
        120deg,
        #302437,
        #59404F,
        #191521
    );
    border: 1px solid rgba(196,119,131,0.35);
    margin-bottom: 30px;
}

.about-eyebrow {
    color: #D8BD91;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.about-hero h1 {
    color: #F8F0ED;
    font-family: 'Cormorant Garamond', serif;
    font-size: 54px;
    margin: 12px 0;
}

.about-hero p {
    color: #E5BDAF;
    font-size: 16px;
    max-width: 750px;
}

.about-card {
    background: linear-gradient(
        145deg,
        rgba(89,64,79,0.30),
        rgba(25,21,33,0.75)
    );
    border: 1px solid rgba(196,119,131,0.25);
    border-radius: 14px;
    padding: 23px;
    min-height: 145px;
    margin-bottom: 15px;
}

.about-card h3 {
    color: #E5BDAF;
    font-family: 'Cormorant Garamond', serif;
    font-size: 23px;
    margin-bottom: 8px;
}

.about-card p {
    color: #C7B6BF;
    font-size: 14px;
    line-height: 1.7;
}

.section-label {
    color: #D8BD91;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 5px;
}
</style>
""", unsafe_allow_html=True)

# CUSTOM SIDEBAR NAVIGATION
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
    
    
# HERO SECTION
st.markdown("""
<div class="about-hero">
    <div class="about-eyebrow">
        PROJECT OVERVIEW · MACHINE LEARNING
    </div>
    <h1>LoanGuard AI</h1>
    <p>
        AI-Powered Loan Default Risk Prediction System
        Using Machine Learning
    </p>
    <p>
        Exploring how data-driven intelligence can help
        understand financial risk through predictive analytics
        and explainable machine learning.
    </p>
</div>
""", unsafe_allow_html=True)


# PROJECT SNAPSHOT
st.markdown('<div class="section-label">01 — PROJECT SNAPSHOT</div>',
            unsafe_allow_html=True)
st.subheader("An Overview of LoanGuard AI")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="about-card">
        <h3>150,000</h3>
        <p>Customer records in the original dataset.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="about-card">
        <h3>10 Features</h3>
        <p>Financial and customer-related input attributes.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="about-card">
        <h3>Binary Classification</h3>
        <p>Predicting serious credit delinquency within two years.</p>
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")


# PROJECT OVERVIEW
st.markdown('<div class="section-label">02 — THE CONCEPT</div>',
            unsafe_allow_html=True)
st.subheader("What is LoanGuard AI?")

st.markdown("""
<p style="color:#C7B6BF; font-family:'Outfit', sans-serif; line-height:1.9;">
LoanGuard AI is an academic machine learning project that analyses financial and credit-related information to estimate the likelihood of serious credit delinquency within two years.
</p>

<p style="color:#C7B6BF; font-family:'Outfit', sans-serif; line-height:1.9;">
The system uses classification algorithms to identify patterns in historical customer data and generate risk probability estimates.
</p>

<p style="color:#C7B6BF; font-family:'Outfit', sans-serif; line-height:1.9;">
It also provides model performance analysis and feature importance insights to make the machine learning process easier to understand.
</p>
""", unsafe_allow_html=True)


st.markdown("---")


# OBJECTIVES
st.markdown('<div class="section-label">03 — PROJECT GOALS</div>',
            unsafe_allow_html=True)
st.subheader("Project Objectives")

objectives = [
    ("01", "Data Preparation",
     "Clean, transform and prepare the dataset for machine learning."),
    ("02", "Exploratory Analysis",
     "Explore customer attributes and identify patterns in the data."),
    ("03", "Model Development",
     "Train Logistic Regression and Random Forest classifiers."),
    ("04", "Model Evaluation",
     "Compare models using accuracy, precision, recall, F1-score and ROC-AUC."),
    ("05", "Risk Prediction",
     "Build an interactive interface to estimate delinquency risk."),
    ("06", "Explainable AI",
     "Explore feature importance to understand model behaviour.")
]

for i in range(0, len(objectives), 2):
    c1, c2 = st.columns(2)

    for col, item in zip([c1, c2], objectives[i:i+2]):
        with col:
            st.markdown(f"""
            <div class="about-card">
                <div class="about-eyebrow">{item[0]}</div>
                <h3>{item[1]}</h3>
                <p>{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)


st.markdown("---")


# WORKFLOW
st.markdown('<div class="section-label">04 — METHODOLOGY</div>',
            unsafe_allow_html=True)
st.subheader("Machine Learning Workflow")

workflow = [
    ("01", "Dataset Collection"),
    ("02", "Data Cleaning"),
    ("03", "Exploratory Data Analysis"),
    ("04", "Data Preprocessing"),
    ("05", "Model Training"),
    ("06", "Model Evaluation"),
    ("07", "Prediction & Insights")
]

cols = st.columns(4)

for i, (number, step) in enumerate(workflow):
    with cols[i % 4]:
        st.markdown(f"""
        <div class="about-card" style="min-height:115px;">
            <div class="about-eyebrow">{number}</div>
            <p style="color:#F8F0ED;font-weight:600;">{step}</p>
        </div>
        """, unsafe_allow_html=True)


st.markdown("---")


# TECHNOLOGY STACK
st.markdown('<div class="section-label">05 — TECHNOLOGY</div>',
            unsafe_allow_html=True)
st.subheader("Technology Stack")

technologies = [
    ("Python", "Core programming language"),
    ("Pandas & NumPy", "Data processing and numerical computing"),
    ("Matplotlib & Seaborn", "Data visualization and analysis"),
    ("Scikit-learn", "Machine learning and model evaluation"),
    ("Streamlit", "Interactive web application"),
    ("Plotly", "Interactive charts and visualizations"),
    ("Joblib", "Saving and loading the trained model")
]

for i in range(0, len(technologies), 2):
    c1, c2 = st.columns(2)

    for col, item in zip([c1, c2], technologies[i:i+2]):
        with col:
            st.markdown(f"""
            <div class="about-card" style="min-height:105px;">
                <h3>{item[0]}</h3>
                <p>{item[1]}</p>
            </div>
            """, unsafe_allow_html=True)


st.markdown("---")


# DATASET INFORMATION
st.markdown('<div class="section-label">06 — DATASET</div>',
            unsafe_allow_html=True)
st.subheader("Understanding the Data")

st.markdown("""
<div class="about-card">
    <h3>Give Me Some Credit Dataset</h3>
    <p>
        The project uses historical credit-related customer
        information from the Give Me Some Credit dataset.
        It contains 150,000 customer records and 10 input features.
    </p>
    <p>
        <b style="color:#E5BDAF;">Target variable:</b>
        SeriousDlqin2yrs
    </p>
    <p>
        <b style="color:#E5BDAF;">Target 0:</b>
        No serious delinquency within two years.
    </p>
    <p>
        <b style="color:#E5BDAF;">Target 1:</b>
        Serious delinquency within two years.
    </p>
</div>
""", unsafe_allow_html=True)


st.markdown("---")


# DISCLAIMER
st.markdown('<div class="section-label">07 — IMPORTANT NOTE</div>',
            unsafe_allow_html=True)
st.subheader("Project Disclaimer")

st.markdown("""
<p style="
    color: #806477;
    font-family: 'Outfit', sans-serif;
    font-size: 14px;
    line-height: 1.9;
">
LoanGuard AI is an academic demonstration developed for educational purposes. Its predictions are estimates based on historical data and model patterns. They should not be treated as actual loan approval decisions, financial advice, or a substitute for professional credit assessment.
</p>
""", unsafe_allow_html=True)

# FOOTER
st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px 0;">
    <p style="color:#D8BD91;font-size:12px;letter-spacing:2px;">
        LOANGUARD AI
    </p>
    <p style="color:#C7B6BF;font-size:13px;">
        Developed as a Data Science Internship Project
    </p>
</div>
""", unsafe_allow_html=True)
