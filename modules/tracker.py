import pandas as pd
from datetime import datetime

def track(job):

    df = pd.DataFrame([
        {
            "job": job,
            "status": "Applied",
            "date": datetime.now()
        }
    ])

    df.to_csv(
        "data/applied_jobs.csv",
        mode="a",
        index=False,
        header=False
    )