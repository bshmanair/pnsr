#to test whether the values for sensors can actually be achieved and are not impossible
import pandas as pd
path=r"CPRI_Hackathon_Cleaned_no_outliers.xlsx"
sensor=["Sensor_S1", "Sensor_S2", "Sensor_S3", "Sensor_S4"]
df=pd.read_excel(path)
for col in sensor:
    print(col)
    print("Min:", df[col].min())
    print("Max:", df[col].max())