import pandas as pd

df = pd.read_csv("data/applied_jobs.csv")

print("Total Applications:", len(df))

print("\nStatus Count:")
print(df["status"].value_counts())