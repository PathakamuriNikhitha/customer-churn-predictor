import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# 1. Load dataset
df = pd.read_excel("Telco_customer_churn.xlsx")


# 2. Select useful columns
df = df[
    [
        "Tenure Months",
        "Monthly Charges",
        "Total Charges",
        "Contract",
        "Internet Service",
        "Payment Method",
        "Churn Value"
    ]
]


# 3. Convert Total Charges to numeric
df["Total Charges"] = pd.to_numeric(
    df["Total Charges"],
    errors="coerce"
)


# 4. Remove rows where target is missing
df = df.dropna(subset=["Churn Value"])


# 5. Separate features and target
X = df.drop("Churn Value", axis=1)
y = df["Churn Value"]


# 6. Identify numerical and categorical columns
numerical_features = [
    "Tenure Months",
    "Monthly Charges",
    "Total Charges"
]

categorical_features = [
    "Contract",
    "Internet Service",
    "Payment Method"
]


# 7. Preprocessing
numerical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])


preprocessor = ColumnTransformer([
    ("num", numerical_pipeline, numerical_features),
    ("cat", categorical_pipeline, categorical_features)
])


# 8. Create complete ML pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])


# 9. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# 10. Train model
model.fit(X_train, y_train)


# 11. Make predictions on test data
y_pred = model.predict(X_test)


# 12. Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


# 13. Save complete pipeline
joblib.dump(model, "churn_model.pkl")

print("\nModel Saved Successfully!")