from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.saucedemo.com/")

wait = WebDriverWait(driver, 10)

try:
    username = wait.until(
        EC.presence_of_element_located((By.ID, "user-name"))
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

    products = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )

    print("Login successful!")
    print("Page heading:", products.text)

except TimeoutException:
    print("An element did not become ready in time.")

finally:
    input("Press Enter to close browser...")
    driver.quit()