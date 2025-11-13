import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, f1_score, matthews_corrcoef, confusion_matrix
import numpy as np
import re

file_path = 'MCI.csv'
df = pd.read_csv(file_path)

#All class options from the 3 required datasets
df_transposed = df.T
df_transposed.columns = df_transposed.iloc[0] 
df_transposed = df_transposed.drop(df_transposed.index[0]) 
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'AD.*', 'AD', x))
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'NDC.*', 'NDC', x))
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'OD.*', 'OD', x))  
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'MCI-MCI.*', 'MCI-MCI', x))  
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'MCI-OD.*', 'MCI-OD', x))  
df_transposed.index = df_transposed.index.to_series().apply(lambda x: re.sub(r'MCI-AD.*', 'MCI-AD', x))  

#Attempting to use this during selection consideration lead to many errors and other issues
if 'Follow-up-Diagnosis' in df_transposed.columns:
    df_transposed = df_transposed.drop(columns=['Follow-up-Diagnosis'])

y = df_transposed.index  
X = df_transposed.reset_index(drop=True)  

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

#Trains the k-NN classifier, this works by
#finding the 5 nearest neighbours and then
#using that data to make predictions, I chose
#5 since 10 lowered the accuracy and anything less
#was too small of a sample size to get valid results 
k = 5
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X_train, y_train)

#Predictions to see the accuracy of the training
y_pred = knn.predict(X_test)

#Calculate performance measures
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')
mcc = matthews_corrcoef(y_test, y_pred)

cm = confusion_matrix(y_test, y_pred)

#Calculations for sensitivity and specificity for all classes
num_classes = cm.shape[0]
sensitivity = np.zeros(num_classes)
specificity = np.zeros(num_classes)

for i in range(num_classes):
    tp = cm[i, i] 
    fn = cm[i, :].sum() - tp  
    fp = cm[:, i].sum() - tp  
    tn = cm.sum() - (tp + fn + fp) 

    sensitivity[i] = tp / (tp + fn) if (tp + fn) > 0 else 0
    specificity[i] = tn / (tn + fp) if (tn + fp) > 0 else 0

youden_j = sensitivity + specificity - 1
average_youden_j = np.mean(youden_j)


print("\nSensitivity and Specificity for each sample type:")
for i, class_label in enumerate(label_encoder.classes_):
    print(f"Class '{class_label}':")
    print(f"  Sensitivity: {sensitivity[i]:.2f}")
    print(f"  Specificity: {specificity[i]:.2f}")

print(f"\nAverage Sensitivity: {np.mean(sensitivity):.2f}")
print(f"Average Specificity: {np.mean(specificity):.2f}")
print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"F1-Score (Weighted): {f1:.2f}")
print(f"Matthews Correlation Coefficient: {mcc:.2f}")
print(f"Average Youden’s J Statistic: {average_youden_j:.2f}")
