import pandas as pd
from scipy.stats import skew
path=r"CPRI_Hackathon_Cleaned_missing_and_redundant.xlsx"
df=pd.read_excel(path)
pandas_skew = df.skew(numeric_only=True)
print("\nPandas Skewness for all columns:")
print(pandas_skew)
