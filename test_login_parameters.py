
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


@pytest.mark.parametrize(
    "username, password, expected_text",
    [
        ("standard_user", "secret_sauce", "Products"),
        ("locked_out_user", "secret_sauce", "locked out"),
        ("standard_user", "wrong_password", "Username and password do not match")
    ]
)
def test_login(browser, username, password, expected_text):

    wait = WebDriverWait(browser, 10)

    wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys(username)

    browser.find_element(By.ID, "password").send_keys(password)

    browser.find_element(By.ID, "login-button").click()

    if username == "standard_user" and password == "secret_sauce":

        heading = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )

        actual_text = heading.text

    else:

        error = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "[data-test='error']")
            )
        )

        actual_text = error.text

    assert expected_text.lower() in actual_text.lower()
