import pandas as pd
from sklearn.feature_selection import VarianceThreshold, RFE
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, matthews_corrcoef, classification_report
import numpy as np

# Load dataset with header row
file_path = 'Iris.csv'  # Replace with the path to your dataset
df = pd.read_csv(file_path)

# Drop the 'Id' column as it's not needed for training
df = df.drop(columns=['Id'])

# Separate features and labels
X = df.drop(columns=['Species'])  # Features
y = df['Species']  # Labels

# Encode the class labels into numerical format
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Variance Threshold for feature selection
selector = VarianceThreshold(threshold=0.1)
X_var_thresh = selector.fit_transform(X)

# Recursive Feature Elimination (RFE)
model = RandomForestClassifier(random_state=42)
rfe = RFE(estimator=model, n_features_to_select=2)  # Adjust the number of features to select as needed
X_rfe = rfe.fit_transform(X_var_thresh, y_encoded)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X_rfe, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

# Train the model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate confusion matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)

# Calculate performance metrics
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')  # Average for multi-class classification
mcc = matthews_corrcoef(y_test, y_pred)

# Calculate sensitivity and specificity for multi-class
# These metrics are more complex for multi-class; here we use classification report for better details
report = classification_report(y_test, y_pred, target_names=label_encoder.classes_)
print("\nClassification Report:")
print(report)

# Output results
print(f"Accuracy: {accuracy:.2f}")
print(f"F1-Score (Weighted): {f1:.2f}")
print(f"Matthews Correlation Coefficient (MCC): {mcc:.2f}")
