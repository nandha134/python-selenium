from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login(driver, username, password):

    wait = WebDriverWait(driver, 10)

    user = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )
    user.send_keys(username)

    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "login-button").click()


def test_successful_login():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get("https://www.saucedemo.com/")

        login(driver, "standard_user", "secret_sauce")

        heading = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "title")
            )
        )

        assert heading.text == "Products"

    finally:
        driver.quit()


def test_locked_out_login():

    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        driver.get("https://www.saucedemo.com/")

        login(driver, "locked_out_user", "secret_sauce")

        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )

        assert "locked out" in error.text.lower()

    finally:
        driver.quit()
