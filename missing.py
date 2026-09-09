path=r"CPRI_Hackathon_Cleaned.xlsx"
import pandas as pd
df=pd.read_excel(path)
df=df.dropna()
df.to_excel('CPRI_Hackathon_Cleaned_missing_and_redundant.xlsx',index=False)
print(len(df))