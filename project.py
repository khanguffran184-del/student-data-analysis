import pandas as pd

df = pd.read_csv("student.csv")

df["name"] = df["name"].str.strip().str.lower().str.title()
df["marks"] = df["marks"].fillna(0)
df = df.drop_duplicates()

print("Average:", df["marks"].mean())
print("Max:", df["marks"].max())
print("Min:", df["marks"].min())

print(df[df["marks"] == df["marks"].max()])