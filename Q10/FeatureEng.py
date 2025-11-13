import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('USPresidency.csv')

#Creates a new feature by combining samples
df['Total_Q'] = df[['Q1', 'Q2', 'Q3', 'Q4']].sum(axis=1)

#Creates a new feature as a binary number depending if it's greater than 0
df['Q1_High'] = (df['Q1'] > 0).astype(int)
df['Q12_High'] = (df['Q12'] > 0).astype(int)

#Creates new feature by multiplying samples
df['Q2_Q3_Interaction'] = df['Q2'] * df['Q3']
df['Q7_Q9_Interaction'] = df['Q7'] * df['Q9']

#New dataset with engineered features
features = df[['Total_Q', 'Q1_High', 'Q12_High', 'Q2_Q3_Interaction', 'Q7_Q9_Interaction']]
target = df['Target']

X_train, X_test, y_train, y_test = train_test_split(features, target, test_size=0.2, random_state=42)

#Scales the features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
fig, axs = plt.subplots(2, 2, figsize=(12, 12))
axs = axs.flatten()  

#Compares the new features
feature_pairs = [
    ('Total_Q', 'Q1_High'),
    ('Total_Q', 'Q12_High'),

    ('Total_Q', 'Q2_Q3_Interaction'),
    ('Total_Q', 'Q7_Q9_Interaction'),
]

for i, (x_feature, y_feature) in enumerate(feature_pairs):
    axs[i].scatter(X_train[y_train == 0, features.columns.get_loc(x_feature)], 
                   X_train[y_train == 0, features.columns.get_loc(y_feature)], 
                   color='red', label='Class 0', alpha=0.6)
    axs[i].scatter(X_train[y_train == 1, features.columns.get_loc(x_feature)], 
                   X_train[y_train == 1, features.columns.get_loc(y_feature)], 
                   color='blue', label='Class 1', alpha=0.6)
    
    axs[i].set_title(f'{x_feature} vs {y_feature}')
    axs[i].set_xlabel(x_feature + ' (Scaled)')
    axs[i].set_ylabel(y_feature + ' (Scaled)')
    axs[i].legend()
    axs[i].grid()

plt.tight_layout()
plt.show()
