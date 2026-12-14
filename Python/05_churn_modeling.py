
import pandas as pd
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "Dataset" / "Cleaned" / "telco_churn_cleaned.csv"
MODEL_DIR = PROJECT_DIR / "Models"
REPORT_DIR = PROJECT_DIR / "Reports"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Load and prepare data
df = pd.read_csv(DATA_PATH)
df = df.drop(columns=["customerID"])

X = df.drop(columns=["Churn"])
y = df["Churn"].map({"No": 0, "Yes": 1})

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "str"]
).columns.tolist()

# 2. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 3. Create preprocessing pipeline
def build_preprocessor():
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    return ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ])

# 4. Define models
models = {
    "Logistic Regression": Pipeline([
        ("preprocessor", build_preprocessor()),
        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        ))
    ]),

    "Random Forest": Pipeline([
        ("preprocessor", build_preprocessor()),
        ("classifier", RandomForestClassifier(
            n_estimators=300,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        ))
    ])
}

# 5. Train, evaluate and save models
results = []
report_lines = []

report_lines.append("=" * 70)
report_lines.append("CUSTOMER CHURN - MODEL TRAINING AND EVALUATION")
report_lines.append("=" * 70)

report_lines.append(f"\nTotal records: {len(df)}")
report_lines.append(f"Training records: {len(X_train)}")
report_lines.append(f"Testing records: {len(X_test)}")
report_lines.append("Train-test split: 80:20")
report_lines.append("Random state: 42")
report_lines.append("Stratified split: Yes")
report_lines.append("Positive class: Churn (Yes)")

for model_name, model in models.items():

    print("\n" + "=" * 70)
    print(f"TRAINING: {model_name.upper()}")
    print("=" * 70)

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, zero_division=0)
    recall = recall_score(y_test, y_pred, zero_division=0)
    f1 = f1_score(y_test, y_pred, zero_division=0)

    cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")

    print("\nConfusion Matrix")
    print("Rows = Actual, Columns = Predicted")
    print("Labels = No Churn (0), Churn (1)")
    print(cm)

    print("\nClassification Report")
    print(classification_report(
        y_test,
        y_pred,
        labels=[0, 1],
        target_names=["No Churn", "Churn"],
        zero_division=0
    ))

    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1_Score": f1
    })

    report_lines.append("\n" + "-" * 70)
    report_lines.append(f"MODEL: {model_name}")
    report_lines.append("-" * 70)
    report_lines.append(f"Accuracy: {accuracy:.4f}")
    report_lines.append(f"Precision: {precision:.4f}")
    report_lines.append(f"Recall: {recall:.4f}")
    report_lines.append(f"F1-score: {f1:.4f}")
    report_lines.append("\nConfusion Matrix:")
    report_lines.append(str(cm))
    report_lines.append("\nClassification Report:")
    report_lines.append(classification_report(
        y_test,
        y_pred,
        labels=[0, 1],
        target_names=["No Churn", "Churn"],
        zero_division=0
    ))

    model_filename = (
        "logistic_regression_model.joblib"
        if model_name == "Logistic Regression"
        else "random_forest_model.joblib"
    )

    joblib.dump(model, MODEL_DIR / model_filename)
    print(f"Model saved: Models/{model_filename}")

# 6. Compare models
results_df = pd.DataFrame(results)

results_df.to_csv(
    REPORT_DIR / "model_comparison.csv",
    index=False
)

report_lines.append("\n" + "=" * 70)
report_lines.append("MODEL COMPARISON")
report_lines.append("=" * 70)
report_lines.append(results_df.to_string(index=False))

report_lines.append("\n\nEvaluation note:")
report_lines.append(
    "Precision measures how many predicted churn cases were correct."
)
report_lines.append(
    "Recall measures how many actual churn cases were identified."
)
report_lines.append(
    "F1-score balances precision and recall."
)
report_lines.append(
    "The default classification threshold is 0.50."
)
report_lines.append(
    "Model performance does not establish causal relationships."
)

report_path = REPORT_DIR / "model_evaluation_results.txt"
report_path.write_text(
    "\n".join(report_lines),
    encoding="utf-8"
)

print("\n" + "=" * 70)
print("FINAL MODEL COMPARISON")
print("=" * 70)
print(results_df.to_string(index=False))

print("\nModel evaluation report saved.")
print("Reports/model_evaluation_results.txt")
print("Reports/model_comparison.csv")
print("\nMODEL TRAINING COMPLETED")
