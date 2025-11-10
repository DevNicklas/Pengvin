import seaborn as sns
import pandas as pd

data = sns.load_dataset("penguins")

data = data.drop(columns=["sex"]) # Remove sex column since it doesn't matter to find the species

cleaned_data = data.dropna()

cleaned_data = pd.get_dummies(cleaned_data, drop_first=True)

print(cleaned_data.head())