import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, f1_score, matthews_corrcoef, confusion_matrix
import numpy as np

file_path = 'Iris.csv'
df = pd.read_csv(file_path)

#Dropped and targeted variables
X = df.drop(columns=['Id', 'Species'])  
y = df['Species']                     

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

#k-NN classifier training
k = 5  
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X_train, y_train)

y_pred = knn.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')
mcc = matthews_corrcoef(y_test, y_pred)

cm = confusion_matrix(y_test, y_pred)

num_classes = cm.shape[0]
sensitivity = np.zeros(num_classes)
specificity = np.zeros(num_classes)

#Calculation for sensitivity and specificity
for i in range(num_classes):
    tp = cm[i, i]  
    fn = cm[i, :].sum() - tp  
    fp = cm[:, i].sum() - tp  
    tn = cm.sum() - (tp + fn + fp)  

    sensitivity[i] = tp / (tp + fn) if (tp + fn) > 0 else 0
    specificity[i] = tn / (tn + fp) if (tn + fp) > 0 else 0

youden_j = sensitivity + specificity - 1
average_youden_j = np.mean(youden_j)

print("\nSensitivity and Specificity for each class:")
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
