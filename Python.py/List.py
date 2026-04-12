import pandas as pd
import os

input_dir = os.path.join(os.getcwd())
df1 = pd.read_csv(os.path.join(input_dir, "Shark_tank_india_pitches.csv"))
df2 = pd.read_csv(os.path.join(input_dir, "Shark_tank_india_sharks.csv"))



filere_Data = pd.merge(df1, df2, on="pitch_number", how="left")
print(filere_Data[filere_Data["ashneer_present"] == 1].sort_values(by="brand_name", ascending=False))