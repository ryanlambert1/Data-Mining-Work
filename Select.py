import pandas as pd
import re
from sklearn.feature_selection import VarianceThreshold, RFE
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

file_path = 'ProteinSample.csv'  #I got the training set and copied it to another file under this name
df = pd.read_csv(file_path)

#Transposse the DataFrame
df_transposed = df.T

df_transposed.columns = df_transposed.iloc[0]  #Sets first row as header
df_transposed = df_transposed.drop(df_transposed.index[0])  

#Gets all possible sample types from the 3 sets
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

#Separates features and labels
y = df_transposed.index 
X = df_transposed.reset_index(drop=True)  

#Encodes the class labels into numerical format
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

#Uses variance threshold to remove outliers from contention
selector = VarianceThreshold(threshold=0.1)
X_var_thresh = selector.fit_transform(X)

#Recursive Feature Elimination (type of greedy heuristic)
#This works by recursively removing the least important features
#dependant on the model and leaves the 15 most important variables
#I chose 15 as the number since it had the best accuracy and made
#question 3C much easier
model = RandomForestClassifier(random_state=42)
rfe = RFE(estimator=model, n_features_to_select=15)
X_rfe = rfe.fit_transform(X_var_thresh, y_encoded)

selected_features = X.columns[selector.get_support()][rfe.support_]
X_train, X_test, y_train, y_test = train_test_split(X_rfe, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded)

#Train and checks model accuracy
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Selected Features:")
print("\n".join(f"~ {feature}" for feature in selected_features))
print(f"\nModels Accuracy: {accuracy * 100:.2f}%")
