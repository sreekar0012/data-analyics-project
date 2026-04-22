# %%
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
import os
import seaborn as sns
import matplotlib.pyplot as plt

print("Starting Phase 8: Machine Learning Modeling...")
print("Goal: Predict Accident Severity using a Random Forest Classifier")

# %%
# Load the cleaned dataset
script_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
os.chdir(script_dir)

data_path = '../data/processed/cleaned_accident_data.csv'
if not os.path.exists(data_path):
    data_path = 'data/processed/cleaned_accident_data.csv'

df = pd.read_csv(data_path)

# Drop rows with entirely null targets if any exist
df = df.dropna(subset=['Accident Severity'])

# %%
# Select Features and Target
# We choose intuitive features that are known BEFORE or AT THE TIME of the accident
target = 'Accident Severity'
features = [
    'Time_Category',
    'Weather Conditions',
    'Road Type',
    'Lighting Conditions',
    'Speed Limit (km/h)',
    'Driver Age',
    'Alcohol Involvement',
    'Vehicle Type Involved'
]

X = df[features].copy()
y = df[target].copy()

# %%
# Preprocessing: Handle Categorical Values via Label Encoding
print("\nEncoding Categorical Features...")
le_dict = {}

for col in X.columns:
    if X[col].dtype == 'object':
        le = LabelEncoder()
        # Convert to string and handle 'Unknown'
        X[col] = X[col].astype(str).fillna('Unknown')
        X[col] = le.fit_transform(X[col])
        le_dict[col] = le

# Target variable encoding
y_le = LabelEncoder()
y_encoded = y_le.fit_transform(y)

# Handle any remaining NaN values in numeric features (like numerical 'Driver Age' or 'Speed Limit')
X = X.fillna(X.median())

# %%
# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.25, random_state=42)

print(f"Training dataset shape: {X_train.shape}")
print(f"Testing dataset shape: {X_test.shape}")

# %%
# Train the Model
rf_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
print("\nTraining Random Forest Classifier...")
rf_model.fit(X_train, y_train)

# %%
# Evaluate the Model
y_pred = rf_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\n✅ Model Training Complete. Overall Accuracy: {accuracy:.4f} ({accuracy * 100:.2f}%)")

print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred, target_names=y_le.classes_))

# %%
# Feature Importance Visualization
importance = rf_model.feature_importances_
feature_names = X.columns
importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': importance}).sort_values(by='Importance', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=importance_df, palette='viridis')
plt.title('Feature Importance in Predicting Accident Severity')
plt.xlabel('Importance Score')
plt.ylabel('Feature')
plt.show()

print("\nMachine Learning Phase Completed Successfully!")
# %%
