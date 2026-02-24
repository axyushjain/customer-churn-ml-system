import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load preprocessed data
df = pd.read_csv("data/cleaned_from_sql.csv")

# Basic preprocessing again (so file is standalone)

df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce')
df = df.dropna()
df['churn'] = df['churn'].map({'Yes': 1, 'No': 0})
df = pd.get_dummies(df, columns=['gender', 'contract'], drop_first=True)

X = df.drop(['customer_id', 'churn'], axis=1)
y = df['churn']

scaler = StandardScaler()
num_cols = ['tenure', 'monthly_charges', 'total_charges']
X[num_cols] = scaler.fit_transform(X[num_cols])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# Logistic Regression
# ----------------------------

log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train, y_train)

log_preds = log_model.predict(X_test)

print("===== Logistic Regression =====")
print("Accuracy:", accuracy_score(y_test, log_preds))
print(confusion_matrix(y_test, log_preds))
print(classification_report(y_test, log_preds))

import pandas as pd

# Get feature importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": log_model.coef_[0]
})

importance["Absolute_Coefficient"] = importance["Coefficient"].abs()
importance = importance.sort_values(by="Absolute_Coefficient", ascending=False)

print(importance)
# ----------------------------
# Random Forest
# ----------------------------

rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_preds = rf_model.predict(X_test)

print("\n===== Random Forest =====")
print("Accuracy:", accuracy_score(y_test, rf_preds))
print(confusion_matrix(y_test, rf_preds))
print(classification_report(y_test, rf_preds))


import pandas as pd

feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': rf_model.feature_importances_
}).sort_values(by='Importance', ascending=False)

print("\nTop Important Features:")
print(feature_importance.head(5))


import joblib
import os

# Create model folder if not exists
os.makedirs("model", exist_ok=True)

# Save Logistic Regression model
joblib.dump(log_model, "model/churn_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")
joblib.dump(X.columns.tolist(), "model/feature_order.pkl")

print("Final Logistic Regression model saved successfully!")