import pandas as pd

df = pd.read_csv('vgsales.csv')

print("Before cleaning: ")
print(df.isna().sum())
print(df)

df = df.fillna({"Year" : 0})
df = df.fillna({"Publisher" : "Unknown"})

df.drop_duplicates(inplace=True)

print("After cleaning: ")
print(df.isna().sum())
print(df)