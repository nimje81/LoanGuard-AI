# LoanGuard AI
### AI-Powered Loan Default Risk Prediction System Using Machine Learning

**Developed by:** Kumudini Nimje  
**Internship:** Data Science Internship – Digital Earn Solutions  
**Project Year:** 2026

## Project Overview

LoanGuard AI is a machine learning project that analyzes historical financial and credit-related information to estimate the likelihood of serious credit delinquency within two years.

The project uses the Give Me Some Credit dataset and applies machine learning classification algorithms to identify patterns associated with credit risk.

An interactive Streamlit dashboard allows users to explore predictions, model performance, and feature importance.

## Objectives

- Analyze historical credit data.
- Clean and preprocess financial records.
- Perform exploratory data analysis.
- Train and compare machine learning models.
- Evaluate classification performance.
- Build an interactive prediction dashboard.
- Identify important factors associated with credit delinquency.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Plotly
- Joblib
- Jupyter Notebook

## Machine Learning Models

1. Logistic Regression
2. Random Forest Classifier

### Model Performance

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 0.86 | 0.84 |
| Precision (Delinquency) | 0.26 | 0.25 |
| Recall (Delinquency) | 0.62 | 0.69 |
| F1-Score (Delinquency) | 0.37 | 0.37 |
| ROC-AUC | 0.8205 | 0.8628 |

Random Forest achieved a higher ROC-AUC and recall for the delinquency class in this evaluation. Both models have limitations, particularly in precision.

## Project Features

- Interactive dashboard
- AI-powered delinquency risk prediction
- Customer financial information input
- Model performance comparison
- Confusion matrix visualization
- Feature importance analysis
- Project documentation

## Dataset

**Dataset:** Give Me Some Credit

The dataset contains 150,000 customer records and 10 input features, with `SeriousDlqin2yrs` as the target variable.

- `0` – No serious delinquency
- `1` – Serious delinquency

## Project Structure

```text
LoanGuard-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── LoanGuard_AI.ipynb
│
├── assets/
│   └── css/
│       └── style.css
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   └── loan_default_model.joblib
│
├── pages/
│   ├── 1_Dashboard.py
│   ├── 2_AI_Prediction.py
│   ├── 3_Model_Performance.py
│   ├── 4_Feature_Insights.py
│   └── 5_About_Project.py
│
└── src/
    ├── prepare_dataset.py
    └── train_model.py
```

## Installation and Execution

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd LoanGuard-AI
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## Important Disclaimer

LoanGuard AI is an academic demonstration developed for educational purposes. Its predictions estimate serious credit delinquency based on historical data and model patterns. They must not be used as actual loan approval or rejection decisions, or as a substitute for professional credit assessment.
