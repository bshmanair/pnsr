#checking range
path=r"CPRI_Hackathon_Screening_Dataset_PARTICIPANT.xlsx"
import pandas as pd
df=pd.read_excel(path,sheet_name='Training_Data')
print(df[[
    "Applied_Voltage_kV",
    "Load_Current_A",
    "Ambient_Temperature_C",
    "Test_Duration_min"
]].describe())

#relationship check
print(df[[
    "Applied_Voltage_kV",
    "Load_Current_A",
    "Ambient_Temperature_C",
    "Test_Duration_min"
]].corr())