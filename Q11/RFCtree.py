import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV

df = pd.read_csv('USPresidency.csv')

features = df.drop(columns=['Year', 'Target'])
target = df['Target']

#Uses RFC as the decision tree induction algorithm
model = RandomForestClassifier()

param_grid = {
    'n_estimators': [100, 200],
    'max_depth': [None, 10, 20],
    'min_samples_split': [2, 5],
}

#Makes decisions on best paramaters to use for prediction
grid_search = GridSearchCV(model, param_grid, cv=5)
grid_search.fit(features, target)
best_model = grid_search.best_estimator_

y_pred = best_model.predict(features)

#Correctly classified elections
correct_classifications = sum(y_pred == target)

print(f'Total elections required: {len(target)}')
print(f'Correctly classified elections: {correct_classifications}')
print(f'Classification accuracy: {correct_classifications / len(target) * 100:.2f}%')
