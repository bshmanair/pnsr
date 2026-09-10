import pandas as pd
import numpy as np

path = r"CPRI_Hackathon_Screening_Dataset_PARTICIPANT.xlsx"

df = pd.read_excel(path, sheet_name='Training_Data')

columns = [
    "Applied_Voltage_kV",
    "Load_Current_A",
    "Ambient_Temperature_C",
    "Test_Duration_min",
    "Sensor_S1",
    "Sensor_S2",
    "Sensor_S3",
    "Sensor_S4",
    "Reference_Parameter"
]

#data type check
corrupted = pd.Series(False, index=df.index)
for col in columns:
    converted = pd.to_numeric(df[col], errors="coerce")

    corrupted |= converted.isna() & df[col].notna()

#infinite value check
corrupted |= df[columns].isin([np.inf, -np.inf]).any(axis=1)


#impossible value check
corrupted |= (
    (df["Applied_Voltage_kV"] < 0) |
    (df["Load_Current_A"] < 0) |
    (df["Test_Duration_min"] < 0)
)

corrupted_records = df[corrupted]

print("Total corrupted records:", len(corrupted_records))
print("\nCorrupted records:")
print(corrupted_records)