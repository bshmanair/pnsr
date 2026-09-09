path=r"CPRI_Hackathon_Screening_Dataset_PARTICIPANT.xlsx"
import pandas as pd

df = pd.read_excel(path, sheet_name='Training_Data')
columns=["Applied_Voltage_kV","Load_Current_A","Ambient_Temperature_C",
    "Test_Duration_min","Sensor_S1","Sensor_S2","Sensor_S3",
    "Sensor_S4",
]
duplicate_rows=df[df.duplicated(subset=columns,keep=False)]
if not duplicate_rows.empty:
    print(duplicate_rows.sort_values(columns))
    print(len(duplicate_rows),"number of duplicates")
else:
    print("No duplicates")

df=df.drop_duplicates(subset=columns,keep='first')
print("Removed duplicates")

#need tp drop the redundant data as the variables lead to different reference parameters and this causes a one to many relation 