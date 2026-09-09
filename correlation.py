import pandas as pd

file_path = r"CPRI_Hackathon_Cleaned_no_outliers.xlsx"
df = pd.read_excel(file_path)

df["Validity_Numeric"] = df["Validity_Label"].map({
    "Valid": 1,
    "Invalid": 0
})

input_columns = ["Sensor_S1","Sensor_S2","Sensor_S3","Sensor_S4"]

correlation = df[input_columns + ["Reference_Parameter","Validity_Numeric"]].corr()

result = correlation.loc[
    input_columns,
    ["Reference_Parameter", "Validity_Numeric"]
]

result.columns = [
    "Correlation_with_Reference",
    "Correlation_with_Validity"
]

print("\n========================================")
print("SENSOR vs REFERENCE & VALIDITY")
print("========================================")

print(result.round(3))

print("\n========================================")
print("SENSOR vs SENSOR CORRELATION")
print("========================================")

sensor_correlation = df[
    ["Sensor_S1", "Sensor_S2", "Sensor_S3", "Sensor_S4"]
].corr()

print(sensor_correlation.round(3))

operating_conditions = [
    "Applied_Voltage_kV",
    "Load_Current_A",
    "Ambient_Temperature_C",
    "Test_Duration_min"
]

operating_sensor_correlation = df[
    operating_conditions + input_columns
].corr()

operating_sensor_result = operating_sensor_correlation.loc[
    operating_conditions,
    input_columns
]

print("\n========================================")
print("OPERATING CONDITIONS vs SENSORS")
print("========================================")

print(operating_sensor_result.round(3))
