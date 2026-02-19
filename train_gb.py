import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

# 1. Load and Clean Data
df = pd.read_excel('SmartWatches.xlsx')
df.drop_duplicates(subset=['id'], keep='first', inplace=True)

df['CustAge'].fillna(df['CustAge'].median(), inplace=True)
df['CustAfflGrade'].fillna(df['CustAfflGrade'].median(), inplace=True)
df['LoyalTenure'].fillna(df['LoyalTenure'].median(), inplace=True)
df['CustomerGender'].fillna(df['CustomerGender'].mode()[0], inplace=True)
df['CustCluster'].fillna(df['CustCluster'].mode()[0], inplace=True)
df['CustClusterGrp'].fillna(df['CustClusterGrp'].mode()[0], inplace=True)
df['CustGeoRegion'].fillna(df['CustGeoRegion'].mode()[0], inplace=True)

# 2. Encode and Split
X = df.drop(['WatchbuyInd', 'id'], axis=1)
y = df['WatchbuyInd']
X = pd.get_dummies(X, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train Gradient Boosting
gb_model = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, random_state=42)
gb_model.fit(X_train, y_train)

# 4. Predict and Evaluate
gb_pred = gb_model.predict(X_test)
gb_prob = gb_model.predict_proba(X_test)[:, 1]

print("\n--- Gradient Boosting Results ---")
print("Accuracy:", accuracy_score(y_test, gb_pred))
print("\nClassification Report:\n", classification_report(y_test, gb_pred))
print("ROC-AUC Score:", roc_auc_score(y_test, gb_prob))
