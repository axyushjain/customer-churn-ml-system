import joblib

joblib.dump(log_model, "model/churn_model.pkl")
print("Model saved successfully!")