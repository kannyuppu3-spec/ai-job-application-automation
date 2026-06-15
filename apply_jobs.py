import pandas as pd

jobs = pd.read_csv("data/jobs.csv")

print("Total Jobs:", len(jobs))

for index, row in jobs.iterrows():

    print("\n----------------")
    print("Job:", row["title"])
    print("Link:", row["link"])