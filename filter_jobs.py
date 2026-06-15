import pandas as pd

df = pd.read_csv("data/jobs.csv")

keywords = [
    "python",
    "developer",
    "engineer",
    "backend"
]

filtered = df[
    df["title"].str.lower().apply(
        lambda x: any(keyword in x for keyword in keywords)
    )
]

filtered.to_csv(
    "data/filtered_jobs.csv",
    index=False
)

print("Filtered Jobs:", len(filtered))
