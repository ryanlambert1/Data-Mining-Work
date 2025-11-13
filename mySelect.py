import pandas as pd
from sklearn.feature_selection import VarianceThreshold, RFE
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

file_path = 'Iris.csv'
df = pd.read_csv(file_path)

#Drops columns not needed
X = df.drop(columns=['Id', 'Species'])
y = df['Species']

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

selector = VarianceThreshold(threshold=0.1)
X_var_thresh = selector.fit_transform(X)

#Recursive Feature Elimination 
model = RandomForestClassifier(random_state=42)
rfe = RFE(estimator=model, n_features_to_select=2) #2 lead to the highest accuracy
X_rfe = rfe.fit_transform(X_var_thresh, y_encoded)

selected_features = X.columns[selector.get_support()][rfe.support_]

X_train, X_test, y_train, y_test = train_test_split(X_rfe, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

#Trains model
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Selected Features:")
print("\n".join(f"- {feature}" for feature in selected_features))
print(f"\nModel's Accuracy: {accuracy * 100:.2f}%")
