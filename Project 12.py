import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('penguins_size.csv')

print(df.isnull().sum())

sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
plt.show()

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].fillna(df[col].mode()[0])
    else:
        df[col] = df[col].fillna(df[col].median())

sns.pairplot(df)
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.show()

df.plot(kind='box', subplots=True, layout=(2,3), figsize=(10,10))
plt.show()

sns.countplot(x='sex', data=df)
plt.show()
