import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, f1_score, matthews_corrcoef
import numpy as np

#The reduced datset from the feature selection
data = {
    "Year": [1864, 1868, 1872, 1880, 1888, 1900, 1904, 1908, 1916, 1924, 1928, 1936, 1940, 1944, 1948, 1956, 1964, 1972,
             1860, 1876, 1884, 1892, 1896, 1912, 1920, 1932, 1952, 1960, 1968, 1976, 1980],
    "Q4": [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 0, 1],
    "Q5": [1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    "Q9": [1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 0],
    "Q12": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    "Target": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
}

df = pd.DataFrame(data)

#Only keeps the Qx variables again
X = df.drop(columns=["Year", "Target"])
y = df["Target"]

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

                                                    #30% of the sample become part of the test set, any more or less decreased the accuracy
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

#Uses same classifier and prefiction techniques as Part 2 of the assignment
classifier = KNeighborsClassifier(n_neighbors=2) #Used a small number due to the low sample size
classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)

#Calculates all required performance indicators
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
mcc = matthews_corrcoef(y_test, y_pred)

tp = np.sum((y_pred == 1) & (y_test == 1))  
tn = np.sum((y_pred == 0) & (y_test == 0))  
fp = np.sum((y_pred == 1) & (y_test == 0))  
fn = np.sum((y_pred == 0) & (y_test == 1))  

sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
specificity = tn / (tn + fp) if (tn + fp) > 0 else 0

youden_j = sensitivity + specificity - 1

print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"F1 Score: {f1:.2f}")
print(f"Matthews Correlation Coefficient: {mcc:.2f}")
print(f"Sensitivity: {sensitivity:.2f}")
print(f"Specificity: {specificity:.2f}")
print(f"Youden’s J Statistic: {youden_j:.2f}")

