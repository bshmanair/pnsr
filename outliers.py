path=r"CPRI_Hackathon_Screening_Dataset_PARTICIPANT.xlsx"
import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_excel(path, sheet_name='Training_Data')
column_to_check = ['Applied_Voltage_kV','Load_Current_A', 'Ambient_Temperature_C', 'Test_Duration_min', 'Sensor_S1','Sensor_S2','Sensor_S3','Sensor_S4']

z_scores = np.abs(stats.zscore(df[column_to_check], nan_policy='omit'))
z_outliers = df[z_scores > 3]

print(f"{len(z_outliers)} number of outliers")
print(f"ID's: {z_outliers['Test_ID'].to_list()}" )
