import pandas as pd
import re
from sklearn.feature_selection import VarianceThreshold, RFE
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, matthews_corrcoef

file_path = 'ProteinSample.csv'
df = pd.read_csv(file_path, sep=',')  # Adjust separator if needed

#Transposes DataFrame and cleans labels
df_transposed = df.T
df_transposed.columns = df_transposed.iloc[0]  # Set the first row as header
df_transposed = df_transposed.drop(df_transposed.index[0])
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'AD.*', 'AD', x))
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'NDC.*', 'NDC', x))

y = df_transposed.index  
X = df_transposed.reset_index(drop=True)

#Encodes class labels into numerical format
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

#Variance Threshold for feature selection
selector = VarianceThreshold(threshold=0.1)
X_var_thresh = selector.fit_transform(X)
model = RandomForestClassifier(random_state=42)
rfe = RFE(estimator=model, n_features_to_select=20)
X_rfe = rfe.fit_transform(X_var_thresh, y_encoded)


X_train, X_test, y_train, y_test = train_test_split(X_rfe, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

#Calculates confusion matrix
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

#The 5 required functions
sensitivity = tp / (tp + fn)
specificity = tn / (tn + fp)

accuracy = accuracy_score(y_test, y_pred)

f1 = f1_score(y_test, y_pred)

mcc = matthews_corrcoef(y_test, y_pred)

youden_j = sensitivity + specificity - 1

print(f"Sensitivity (Recall): {sensitivity:.2f}")
print(f"Specificity: {specificity:.2f}")
print(f"Accuracy: {accuracy:.2f}")
print(f"F1-Score: {f1:.2f}")
print(f"Matthews Correlation Coefficient (MCC): {mcc:.2f}")
print(f"Youden’s J statistic: {youden_j:.2f}")
