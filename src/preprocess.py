import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load data extracted from SQL
df = pd.read_csv("data/cleaned_from_sql.csv")

print("Initial shape:", df.shape)


# 1. Handle Missing Values

df['total_charges'] = pd.to_numeric(df['total_charges'], errors='coerce')
df = df.dropna()

print("After removing missing values:", df.shape)


# 2. Convert Target Column

df['churn'] = df['churn'].map({'Yes': 1, 'No': 0})


# 3. Encode Categorical Variables

df = pd.get_dummies(df, columns=['gender', 'contract'], drop_first=True)


# 4. Separate Features & Target

X = df.drop(['customer_id', 'churn'], axis=1)
y = df['churn']


# 5. Feature Scaling

scaler = StandardScaler()
num_cols = ['tenure', 'monthly_charges', 'total_charges']
X[num_cols] = scaler.fit_transform(X[num_cols])


# 6. Train-Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Preprocessing completed!")
print("Training set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)