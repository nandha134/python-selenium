from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

print("Page title:", driver.title)
print("Open windows:", driver.window_handles)

time.sleep(3)

username = driver.find_element(By.ID, "user-name")
print("Username field found:", username is not None)

inputs = driver.find_elements(By.TAG_NAME, "input")
print("Total input elements:", len(inputs))

driver.quit()