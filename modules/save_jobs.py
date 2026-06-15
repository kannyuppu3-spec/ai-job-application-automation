import pandas as pd

def save_jobs(job_data):

    df = pd.DataFrame(job_data)

    df.to_csv(
        "data/jobs.csv",
        index=False
    )