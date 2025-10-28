import pandas as pd
import numpy as np

df = pd.read_csv('mental_health_with_mising_value.csv')

# print(df)

# df.isnull().sum().sum()

df['User_ID']