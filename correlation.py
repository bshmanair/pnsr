import pandas as pd
file_path =r"CPRI_Hackathon_Cleaned_no_outliers.xlsx"
df = pd.read_excel(file_path)
df["Validity_Numeric"] = df["Validity_Label"].map({
    "Valid": 1,
    "Invalid": 0
})
input_columns = ["Sensor_S1","Sensor_S2","Sensor_S3","Sensor_S4"]

correlation = df[input_columns + [
    "Reference_Parameter",
    "Validity_Numeric"
]].corr()

result = correlation.loc[
    input_columns,
    ["Reference_Parameter", "Validity_Numeric"]
]

result.columns = [
    "Correlation_with_Reference",
    "Correlation_with_Validity"
]

print(result)
print("\n\nSelf Correlation:")
print(df[["Sensor_S1","Sensor_S2","Sensor_S3","Sensor_S4"]].corr())