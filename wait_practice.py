from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.saucedemo.com/")

wait = WebDriverWait(driver, 10)

username = wait.until(
    EC.visibility_of_element_located((By.ID, "user-name"))
)
username.send_keys("standard_user")

password = wait.until(
    EC.visibility_of_element_located((By.ID, "password"))
)
password.send_keys("secret_sauce")

login_button = wait.until(
    EC.element_to_be_clickable((By.ID, "login-button"))
)
login_button.click()

input("Press Enter to close browser...")
driver.quit()