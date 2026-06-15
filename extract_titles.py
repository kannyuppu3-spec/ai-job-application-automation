from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.indeed.com/jobs?q=python+developer")

time.sleep(5)

jobs = driver.find_elements(
    By.CLASS_NAME,
    "jcs-JobTitle"
)

print("Jobs Found:", len(jobs))

for job in jobs[:20]:

    print("-" * 50)

    print("TITLE:")
    print(job.text)

    print("LINK:")
    print(job.get_attribute("href"))

input("Press Enter to close...")
driver.quit()