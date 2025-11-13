import pandas as pd
from sklearn.feature_selection import VarianceThreshold, RFE
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np
import re

# Load dataset
file_path = 'ProteinSample.csv'
df = pd.read_csv(file_path, sep=',')  # Adjust separator if needed

# Step 1: Transpose the DataFrame
df_transposed = df.T

# Step 2: The first row contains the class labels (AD or NDC)
df_transposed.columns = df_transposed.iloc[0]  # Set the first row as header
df_transposed = df_transposed.drop(df_transposed.index[0])  # Drop the first row

# Step 3: Clean the label names
# Convert the index into a column to modify
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'AD.*', 'AD', x))
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'NDC.*', 'NDC', x))

# Step 4: Check cleaned label distribution
y = df_transposed.index  # AD or NDC labels
X = df_transposed.reset_index(drop=True)  # Proteins are features

unique, counts = np.unique(y, return_counts=True)
print(f"Cleaned Label distribution: {dict(zip(unique, counts))}")

# Step 5: Encode the class labels into numerical format
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Step 6: Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

# Step 7: Train with all features (for now) to see if it's working
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Step 8: Make predictions and evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

# Output results
print(f"Model Accuracy (no feature selection): {accuracy * 100:.2f}%")
