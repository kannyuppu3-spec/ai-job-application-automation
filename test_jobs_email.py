import pandas as pd

def load_template():
    with open(
        "templates/email_template.txt",
        "r",
        encoding="utf-8"
    ) as f:
        return f.read()

template = load_template()

jobs = pd.read_csv("data/jobs.csv")

print("Total Jobs:", len(jobs))

for index, row in jobs.iterrows():

    print("\n" + "=" * 50)

    print("JOB TITLE:")
    print(row["title"])

    email_body = template.format(
        job_title=row["title"]
    )

    print("\nGENERATED EMAIL:")
    print(email_body[:300])  # show first 300 chars only