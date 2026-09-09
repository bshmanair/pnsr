import pandas as pd
path=r"CPRI_Hackathon_Cleaned_missing_and_redundant.xlsx"
df=pd.read_excel(path)
columns = ["Applied_Voltage_kV","Load_Current_A","Ambient_Temperature_C",
    "Test_Duration_min","Sensor_S1","Sensor_S2","Sensor_S3","Sensor_S4",
    "Reference_Parameter"
]
ctr=0
outlier_indices=set()
for col in columns:
    Q1=df[col].quantile(0.25)
    Q3=df[col].quantile(0.75)
    IQR=Q3-Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers=df[(df[col]<lower)| (df[col]>upper)]
    print(outliers)
    print("Number of outliers:", len(outliers))
    outlier_indices.update(outliers.index)
    ctr+=len(outliers)
print(f"\n\nTotal outliers: {ctr}")

df = df.drop(index=outlier_indices)
df.to_excel(r"CPRI_Hackathon_Cleaned_no_outliers.xlsx",index=False)
print(len(df))
