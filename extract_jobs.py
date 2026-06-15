from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.indeed.com/jobs?q=python+developer")

time.sleep(5)

print("Page Loaded")

titles = driver.find_elements(By.TAG_NAME, "h2")

print(f"Found {len(titles)} titles")

for title in titles[:10]:
    print(title.text)

input("Press Enter to close...")
driver.quit()