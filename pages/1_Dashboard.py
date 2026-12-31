
import streamlit as st
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="Dashboard | LoanGuard AI",
    page_icon="📊",
    layout="wide"
)

# Load design
from pathlib import Path

css = Path("assets/css/style.css")
if css.exists():
    st.markdown(
        f"<style>{css.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True
    )


    # Hide default Streamlit navigation
st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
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

# Load actual dataset
@st.cache_data
def load_dashboard_data():
    return pd.read_csv("data/processed/loan_default_cleaned.csv")

df = load_dashboard_data()

# Header
st.markdown('<div class="eyebrow">FINANCIAL INTELLIGENCE</div>',
            unsafe_allow_html=True)

st.title("Risk Analytics Dashboard")

st.markdown(
    '<p style="color:#C7B6BF; font-family:Outfit,sans-serif; font-size:15px;">Explore loan applicant patterns, financial indicators and risk distribution.</p>',
    unsafe_allow_html=True
)

st.markdown("""
<div style="
    background: linear-gradient(120deg, #302437, #59404F);
    border: 1px solid #D8BD91;
    border-left: 5px solid #C47783;
    border-radius: 12px;
    padding: 16px 20px;
    color: #F8F0ED;
    font-family: 'Outfit', sans-serif;
    font-size: 15px;
    line-height: 1.6;
">
    <span style="color: #D8BD91; font-weight: 700;">
        ✦ LIVE DATASET ANALYTICS
    </span>
    <br>
    Dashboard insights are generated from the Give Me Some Credit
    dataset containing 150,000 customer records.
</div>
""", unsafe_allow_html=True)

# Actual dataset metrics
st.markdown("### Portfolio Overview")

total_customers = len(df)

low_risk = int((df["SeriousDlqin2yrs"] == 0).sum())
high_risk = int((df["SeriousDlqin2yrs"] == 1).sum())

low_risk_percentage = (low_risk / total_customers) * 100
high_risk_percentage = (high_risk / total_customers) * 100

c1, c2, c3, c4 = st.columns(4)

metric_style = """
    background: linear-gradient(145deg, #302437, #191521);
    border: 1px solid #806477;
    border-radius: 17px;
    padding: 22px 16px;
    min-height: 125px;
"""

def metric_card(column, label, value, subtitle):
    with column:
        st.markdown(
            f"""
            <div style="{metric_style}">
                <div style="
                    color: #C7B6BF;
                    font-family: Outfit, sans-serif;
                    font-size: 14px;
                    margin-bottom: 12px;">
                    {label}
                </div>
                <div style="
                    color: #D8BD91;
                    font-family: 'Cormorant Garamond', serif;
                    font-size: 34px;
                    font-weight: 700;">
                    {value}
                </div>
                <div style="
                    color: #E5BDAF;
                    font-family: Outfit, sans-serif;
                    font-size: 12px;
                    margin-top: 5px;">
                    {subtitle}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

metric_card(c1, "Total Customers", f"{total_customers:,}", "Dataset Records")
metric_card(c2, "No Serious Delinquency", f"{low_risk:,}", f"{low_risk_percentage:.2f}% of customers")
metric_card(c3, "Serious Delinquency", f"{high_risk:,}", f"{high_risk_percentage:.2f}% of customers")
metric_card(c4, "Available Features", "10", "Dataset Features")

st.markdown("---")

# Charts
left, right = st.columns(2)

# Risk distribution
risk_df = pd.DataFrame({
    "Risk Category": [
        "No Serious Delinquency",
        "Serious Delinquency"
    ],
    "Applications": [
        low_risk,
        high_risk
    ]
})

with left:
    st.markdown("### Risk Distribution")

    fig = px.pie(
        risk_df,
        names="Risk Category",
        values="Applications",
        hole=0.65,
        color="Risk Category",
        color_discrete_map={
            "No Serious Delinquency": "#806477",
             "Serious Delinquency": "#D8BD91"
        }
    )

     
    fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",

    font=dict(
        family="Outfit",
        size=14,
        color="#FFFFFF"
    ),

    legend=dict(
        title_text="",
        font=dict(
            family="Outfit",
            size=14,
            color="#FFFFFF"
        )
    ),

    uniformtext_minsize=12,
    uniformtext_mode="hide"
)
    st.plotly_chart(fig, use_container_width=True)

# Delinquency by Age Group
age_df = df.dropna(subset=["age"]).copy()

age_df["Age Group"] = pd.cut(
    age_df["age"],
    bins=[0, 29, 39, 49, 59, 200],
    labels=["Below 30", "30-39", "40-49", "50-59", "60+"]
)

age_df["Risk Category"] = age_df["SeriousDlqin2yrs"].map({
    0: "No Serious Delinquency",
    1: "Serious Delinquency"
})

age_summary = (
    age_df.groupby(
        ["Age Group", "Risk Category"],
        observed=False
    )
    .size()
    .reset_index(name="Customers")
)

with right:
    st.markdown("### Delinquency by Age Group")

    fig2 = px.bar(
        age_summary,
        x="Age Group",
        y="Customers",
        color="Risk Category",
        barmode="group",
        color_discrete_map={
           "No Serious Delinquency": "#806477",
            "Serious Delinquency": "#D8BD91"
        }
    )

    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white",

        xaxis=dict(
            tickfont=dict(
                family="Outfit",
                size=14,
                color="#FFFFFF"
            ),
            title_font=dict(color="#FFFFFF")
        ),

        yaxis=dict(
            tickfont=dict(
                family="Outfit",
                size=14,
                color="#FFFFFF"
            ),
            title_font=dict(color="#FFFFFF")
        ),

        legend=dict(
            font=dict(color="#FFFFFF")
        )
    )

    st.plotly_chart(fig2, use_container_width=True)
    
# Income Analysis
st.markdown("### Applicant Income Analysis")

income_df = df.dropna(subset=["MonthlyIncome"]).copy()

income_df["Income Range"] = pd.cut(
    income_df["MonthlyIncome"],
    bins=[-1, 25000, 50000, 75000, 100000, float("inf")],
    labels=[
        "Below 25K",
        "25K–50K",
        "50K–75K",
        "75K–100K",
        "Above 100K"
    ]
)

income_summary = (
    income_df.groupby("Income Range", observed=False)
    .size()
    .reset_index(name="Applicants")
)

fig3 = px.area(
    income_summary,
    x="Income Range",
    y="Applicants",
    markers=True
)
fig3.update_traces(
    line_color="#D8BD91",
    fillcolor="rgba(216,189,145,0.18)",
    marker=dict(
        color="#C47783",
        size=9,
        line=dict(color="#F8F0ED", width=1)
    )
)

fig3.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white",

    xaxis=dict(
        tickfont=dict(
            family="Outfit",
            size=14,
            color="#FFFFFF"
        ),
        title_font=dict(color="#FFFFFF")
    ),

    yaxis=dict(
        tickfont=dict(
            family="Outfit",
            size=14,
            color="#FFFFFF"
        ),
        title_font=dict(color="#FFFFFF")
    )
)

st.plotly_chart(fig3, use_container_width=True)
