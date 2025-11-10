import seaborn as sns
import pandas as pd

penguins = sns.load_dataset("penguins")

penguins = penguins.drop(columns=["sex"]) # Remove sex column since it doesn't matter to find the species

penguins_clean = penguins.dropna()