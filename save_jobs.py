from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

driver = webdriver.Chrome()

driver.get("https://www.indeed.com/jobs?q=python+developer")

time.sleep(5)

jobs = driver.find_elements(By.CLASS_NAME, "jcs-JobTitle")

data = []

for job in jobs:

    title = job.text.strip()
    link = job.get_attribute("href")

    if title:
        data.append({
            "title": title,
            "link": link
        })

driver.quit()

df = pd.DataFrame(data)

df.to_csv("data/jobs.csv", index=False)

print(f"Saved {len(data)} jobs to data/jobs.csv")