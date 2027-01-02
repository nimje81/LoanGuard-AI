import joblib
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "processed" / "loan_default_cleaned.csv"

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Separate features and target
X = df.drop(columns=["SeriousDlqin2yrs"])
y = df["SeriousDlqin2yrs"]

print("\nFeatures shape:", X.shape)
print("Target shape:", y.shape)

# Check target distribution
print("\nTarget distribution:")
print(y.value_counts())

print("\nTarget percentage:")
print((y.value_counts(normalize=True) * 100).round(2))
# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nData splitting completed!")

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nTraining target distribution:")
print(y_train.value_counts(normalize=True).round(4) * 100)

print("\nTesting target distribution:")
print(y_test.value_counts(normalize=True).round(4) * 100)


from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

# Create preprocessing pipeline
from sklearn.preprocessing import StandardScaler

preprocessor = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Fit on training data and transform both datasets
X_train_processed = preprocessor.fit_transform(X_train)
X_test_processed = preprocessor.transform(X_test)

print("\nMissing value handling completed!")

print("Processed training data:", X_train_processed.shape)
print("Processed testing data:", X_test_processed.shape)
print(
    "Remaining missing values in training:",
    pd.isna(X_train_processed).sum()
)


from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score

# Create Logistic Regression model
logistic_model = LogisticRegression(
    class_weight="balanced",
    max_iter=2000,
    random_state=42
)

# Train the model
logistic_model.fit(X_train_processed, y_train)

# Make predictions
y_pred = logistic_model.predict(X_test_processed)
y_probability = logistic_model.predict_proba(X_test_processed)[:, 1]

# Evaluate the model
print("\n========== LOGISTIC REGRESSION RESULTS ==========")

print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

print("ROC-AUC Score:", round(roc_auc_score(y_test, y_probability), 4))


from sklearn.ensemble import RandomForestClassifier

# Create Random Forest model
random_forest_model = RandomForestClassifier(
    n_estimators=200,
    max_depth=12,
    min_samples_leaf=5,
    class_weight="balanced_subsample",
    random_state=42,
    n_jobs=-1
)

# Train the model
random_forest_model.fit(X_train_processed, y_train)

# Make predictions
rf_pred = random_forest_model.predict(X_test_processed)
rf_probability = random_forest_model.predict_proba(X_test_processed)[:, 1]

# Evaluate the model
print("\n========== RANDOM FOREST RESULTS ==========")

print("\nClassification Report:")
print(classification_report(y_test, rf_pred, zero_division=0))

print(
    "ROC-AUC Score:",
    round(roc_auc_score(y_test, rf_probability), 4)
)

from sklearn.metrics import confusion_matrix

# Logistic Regression confusion matrix
logistic_cm = confusion_matrix(y_test, y_pred)

print("\n========== LOGISTIC REGRESSION CONFUSION MATRIX ==========")
print(logistic_cm)

# Random Forest confusion matrix
rf_cm = confusion_matrix(y_test, rf_pred)

print("\n========== RANDOM FOREST CONFUSION MATRIX ==========")
print(rf_cm)


# Save the trained Random Forest model and preprocessing pipeline

from sklearn.pipeline import Pipeline

saved_model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", random_forest_model)
])

MODEL_FILE = BASE_DIR / "models" / "loan_default_model.joblib"
MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(saved_model, MODEL_FILE)

print("\nModel saved successfully!")
print("Model location:", MODEL_FILE)
