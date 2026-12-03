import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

driver = webdriver.Chrome()

driver.maximize_window()
driver.get("https://www.saucedemo.com/")
try:
    user = WebDriverWait(driver,10).until(
    EC.visibility_of_element_located((By.ID,"user-name")))
    user.send_keys("standard_user")
    print("username field found")
except TimeoutException:
    print("username field not found")

try
password =WebDriverWait(driver,10).until(
    EC.visibility_of_element_located((By.ID,"password")))
password.send_keys("secret_sauce")

login = WebDriverWait(driver,10).until(
    EC.visibility_of_element_located((By.ID,"login-button")))
login.click()


EC.title_contains("swag labs")

input()