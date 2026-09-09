import pandas as pd

file_path = "CPRI_Hackathon_Screening_Dataset_PARTICIPANT.xlsx"
df = pd.read_excel(file_path, sheet_name="Training_Data")
df["Validity_Numeric"] = df["Validity_Label"].map({
    "Valid": 1,
    "Invalid": 0
})

input_columns = ["Applied_Voltage_kV","Load_Current_A","Ambient_Temperature_C","Test_Duration_min","Sensor_S1","Sensor_S2","Sensor_S3","Sensor_S4"]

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