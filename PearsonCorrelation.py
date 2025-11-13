import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

#Loads CSV file, downloaded from provided site with the file name unchanged
df = pd.read_csv("xAPI-Edu-Data.csv")


#Columns for numerical data
numerical_columns = ['raisedhands', 'VisITedResources', 'AnnouncementsView', 'Discussion']

#Check if numerical columns exist
for col in numerical_columns:
  if col not in df.columns:
    raise ValueError(f"Numerical column '{col}' does not exist in the DataFrame.")

#Calculates Pearson's Correlation for numerical columns
correlations = df[numerical_columns].corr()

pd.options.display.float_format = '{:.5f}'.format

print("\nPearson Correlation for numerical data: ")
print(correlations)

#Plots the scatter plot 
sns.pairplot(df[numerical_columns])
plt.suptitle('Scatter Plot for numerical data ', y=1.02)
plt.show()

#Non-numerical columns
nonNumerical_columns = [
  'gender', 'NationalITy', 'PlaceofBirth', 'StageID', 'GradeID', 
  'SectionID', 'Topic', 'Semester', 'Relation', 'ParentAnsweringSurvey', 
  'ParentschoolSatisfaction', 'StudentAbsenceDays'
]

#Performs one-hot encoding on non-numerical columns
df_encoded = pd.get_dummies(df, columns=nonNumerical_columns, drop_first=True)

#Converts boolean columns to int
df_encoded = df_encoded.map(lambda x: 1 if x is True else (0 if x is False else x))

numeric_df_encoded = df_encoded.select_dtypes(include=['float64', 'int64'])
correlation_with_encoded = numeric_df_encoded.corr()

#Filters correlations values to find the more relevant data
filtered_correlations = correlation_with_encoded [
    ((correlation_with_encoded >= 0.45) & (correlation_with_encoded < 0.55)) |
    ((correlation_with_encoded <= -0.45) & (correlation_with_encoded > -0.55))
]

filtered_correlations = filtered_correlations.stack().reset_index()
filtered_correlations.columns = ['Variable 1', 'Variable 2', 'Correlation']

#Removes duplicate rows
filtered_correlations = filtered_correlations[
    filtered_correlations['Variable 1'] < filtered_correlations['Variable 2']
]

print("\nPearson's Correlation values between -0.45 and -0.55 or 0.45 and 0.55: ")
print(filtered_correlations)
