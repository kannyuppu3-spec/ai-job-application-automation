import pandas as pd
from datetime import datetime
from modules.gmail_sender import send_application


def load_template():
    with open(
        "templates/email_template.txt",
        "r",
        encoding="utf-8"
    ) as f:
        return f.read()


template = load_template()

jobs = pd.read_csv("data/jobs.csv")
jobs = jobs.drop_duplicates(subset=["title"])
log_data = []

print("Total Jobs Found:", len(jobs))

# IMPORTANT:
# Use YOUR OWN email for testing first
TEST_EMAIL = "kannyuppu3@gmail.com"

for index, row in jobs.iterrows():

    title = row["title"]

    subject = f"Application for {title}"

    body = template.format(
        job_title=title
    )

    print(f"Sending application for: {title}")

    try:

        send_application(
            receiver_email=TEST_EMAIL,
            subject=subject,
            body=body,
            resume_path="resumes/resume.pdf"
        )

        log_data.append({
    "title": title,
    "status": "SENT",
    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
})

    except Exception as e:

        print("Error:", e)

        log_data.append({
            "title": title,
            "status": "FAILED"
        })

pd.DataFrame(log_data).to_csv(
    "data/applied_jobs.csv",
    index=False
)

print("Process Completed!")