
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By


def test_login(browser):

    login_page = LoginPage(browser)

    login_page.login("standard_user", "secret_sauce")

    heading = browser.find_element(By.CLASS_NAME, "title")

    assert heading.text == "Products"