

import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="AI Prediction | LoanGuard AI",
    page_icon="🤖",
    layout="wide"
)

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load CSS
css = BASE_DIR / "assets" / "css" / "style.css"

if css.exists():
    st.markdown(
        f"<style>{css.read_text(encoding='utf-8')}</style>",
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

## Load trained model

import hashlib
import urllib.request

MODEL_FILE = BASE_DIR / "models" / "loan_default_model.joblib"

MODEL_URL = "https://github.com/nimje81/LoanGuard-AI/releases/download/v1.0.0/loan_default_model.joblib"

EXPECTED_SHA256 = "5ee945d97864c8ea3b03645dfbecfde8b86854ca821ffe473f368e469552cd9b"


@st.cache_resource
def load_model():

    MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Check whether the local model is valid
    if MODEL_FILE.exists():
        file_hash = hashlib.sha256(MODEL_FILE.read_bytes()).hexdigest()

        if file_hash == EXPECTED_SHA256:
            return joblib.load(MODEL_FILE)

    # Download model from GitHub Release
    download_path = MODEL_FILE.with_suffix(".joblib.tmp")

    urllib.request.urlretrieve(MODEL_URL, download_path)

    # Verify downloaded model
    downloaded_hash = hashlib.sha256(download_path.read_bytes()).hexdigest()

    if downloaded_hash != EXPECTED_SHA256:
        download_path.unlink(missing_ok=True)
        raise ValueError("Model checksum verification failed.")

    download_path.replace(MODEL_FILE)

    return joblib.load(MODEL_FILE)


try:
    model = load_model()

except Exception as error:
    st.error(f"Unable to load the trained model: {error}")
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
st.markdown(
    '<div class="eyebrow">INTELLIGENT CREDIT RISK ANALYSIS</div>',
    unsafe_allow_html=True
)

st.title("AI Credit Risk Prediction")

st.markdown(
    '<p style="color:#C7B6BF; font-family:Outfit, sans-serif; font-size:15px;">Explore the estimated likelihood of serious credit delinquency within the next two years.</p>',
    unsafe_allow_html=True
)

st.markdown("---")

st.markdown("### 👤 Customer Financial Information")

st.markdown(
    '<p style="color:#C7B6BF; font-family:Outfit,sans-serif; font-size:15px;">Enter the customer\'s financial details and credit history to generate a machine learning estimate.</p>',
    unsafe_allow_html=True
)

# Prediction form
with st.form("loan_application"):

    col1, col2 = st.columns(2)

    with col1:
        revolving_utilization = st.number_input(
            "Revolving Credit Utilization",
            min_value=0.0,
            max_value=100000.0,
            value=0.50,
            step=0.01,
            help="Ratio of revolving credit used to available credit."
        )

        age = st.number_input(
            "Customer Age (Years)",
            min_value=18,
            max_value=120,
            value=35,
            step=1
        )

        late_30_59 = st.number_input(
            "Late Payments: 30–59 Days",
            min_value=0,
            max_value=95,
            value=0,
            step=1
        )

        debt_ratio = st.number_input(
            "Debt Ratio",
            min_value=0.0,
            max_value=1000000.0,
            value=0.30,
            step=0.01
        )

        monthly_income = st.number_input(
            "Monthly Income (₹)",
            min_value=0,
            value=30000,
            step=1000
        )

    with col2:
        open_credit_lines = st.number_input(
            "Open Credit Lines and Loans",
            min_value=0,
            max_value=100,
            value=5,
            step=1
        )

        late_90 = st.number_input(
            "Late Payments: 90 Days",
            min_value=0,
            max_value=95,
            value=0,
            step=1
        )

        real_estate_loans = st.number_input(
            "Real Estate Loans",
            min_value=0,
            max_value=100,
            value=1,
            step=1
        )

        late_60_89 = st.number_input(
            "Late Payments: 60–89 Days",
            min_value=0,
            max_value=95,
            value=0,
            step=1
        )

        dependents = st.number_input(
            "Number of Dependents",
            min_value=0,
            max_value=20,
            value=0,
            step=1
        )

    submitted = st.form_submit_button(
        "🤖 Analyze Credit Risk",
        use_container_width=True
    )

# Generate prediction
if submitted:

    input_data = pd.DataFrame([{
        "RevolvingUtilizationOfUnsecuredLines": revolving_utilization,
        "age": age,
        "NumberOfTime30-59DaysPastDueNotWorse": late_30_59,
        "DebtRatio": debt_ratio,
        "MonthlyIncome": monthly_income,
        "NumberOfOpenCreditLinesAndLoans": open_credit_lines,
        "NumberOfTimes90DaysLate": late_90,
        "NumberRealEstateLoansOrLines": real_estate_loans,
        "NumberOfTime60-89DaysPastDueNotWorse": late_60_89,
        "NumberOfDependents": dependents
    }])

    probability = model.predict_proba(input_data)[0][1]
    risk_percentage = probability * 100
    prediction = model.predict(input_data)[0]

    st.markdown("---")
    st.markdown("### 📊 Credit Risk Assessment")

    c1, c2 = st.columns(2)

    risk_label = "Higher Risk" if prediction == 1 else "Lower Risk"

    with c1:
        st.markdown(
            f"""
            <div class="lg-card" style="text-align:center; padding:25px;">
                <p style="color:#D8BD91;">
                    Estimated Delinquency Probability
                </p>
                <h1 style="color:#DB8384; font-family:'Cormorant Garamond',serif;">
                    {risk_percentage:.2f}%
                </h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            f"""
            <div class="lg-card" style="text-align:center; padding:25px;">
                <p style="color:#D8BD91;">
                    Model Classification
                </p>
                <h1 style="color:#DB8384; font-family:'Cormorant Garamond',serif;">
                    {risk_label}
                </h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    if prediction == 1:
        message = (
            "The model classified this profile as more likely "
            "to experience serious credit delinquency."
        )
    else:
        message = (
            "The model classified this profile as less likely "
            "to experience serious credit delinquency."
        )

    st.markdown(
        f'<p style="color:#C7B6BF;">{message}</p>',
        unsafe_allow_html=True
    )

    st.markdown("#### Probability Visualization")
    st.markdown(
    f"""
    <div style="
        width:100%;
        height:12px;
        background-color:#59404F;
        border-radius:20px;
        overflow:hidden;
        margin:15px 0;
    ">
        <div style="
            width:{risk_percentage:.2f}%;
            height:100%;
            background:linear-gradient(90deg,#A85D70,#DB8384,#D8BD91);
            border-radius:20px;
        "></div>
    </div>
    """,
    unsafe_allow_html=True
)

    st.caption(
        "This probability is the model's estimated score, "
        "not a guaranteed or necessarily calibrated real-world probability."
    )

    with st.expander("View submitted customer information"):
            
        st.dataframe(input_data, use_container_width=True)

        
# Explanation section
st.markdown("---")

st.markdown(
    """
    <div class="lg-card">
        <h3>🧠 How does AI risk analysis work?</h3>
        <p style="color:#C7B6BF;line-height:1.8;">
            LoanGuard AI uses a trained Random Forest classification
            pipeline to analyze financial information, credit utilization,
            debt ratio and previous payment history. It estimates the
            likelihood of serious credit delinquency within two years.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<p style="
    color: #806477;
    font-family: 'Outfit', sans-serif;
    font-size: 13px;
    line-height: 1.8;
">
Academic demonstration only. This model is not a lending decision system and must not be used to approve or reject real loan applications.
</p>
""", unsafe_allow_html=True)
