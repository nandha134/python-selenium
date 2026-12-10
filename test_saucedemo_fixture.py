
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def browser():

    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://www.saucedemo.com/")

    yield driver

    driver.quit()


def login(driver, username, password):

    wait = WebDriverWait(driver, 10)

    user = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )
    user.send_keys(username)

    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "login-button").click()


def test_successful_login(browser):

    login(browser, "standard_user", "secret_sauce")

    heading = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )

    assert heading.text == "Products"


def test_locked_out_login(browser):

    login(browser, "locked_out_user", "secret_sauce")

    error = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert "locked out" in error.text.lower()

