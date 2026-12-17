import pytest

from pages.taskclass import Log
from pages.product_page import ProductPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By
@pytest.mark.parametrize("username,password,expected",[("standard_user","secret_sauce","Products"),
                                                  ("locked_out_user","secret_sauce","locked out"),
                                                  ("standard_user","wrong_password", "do not match")])


def test_case(browser,username,password,expected):
    login_page = Log(browser)
    login_page.login(username,password)
    if username == "standard_user" and password == "secret_sauce":
        result = browser.find_element(By.CLASS_NAME, "title").text
    else:
        result = login_page.get_error()

    assert expected.lower() in result.lower()
def test_login(browser):

    login_page = Log(browser)

    login_page.login("standard_user","secret_sauce")
    heading = login_page.get_heading()
    assert "products" in heading.lower()


def test_login2(browser):
    login_page = Log(browser)
    login_page.login("locked_out_user","secret_sauce")
    locked = login_page.error_msg()
    assert "locked" in locked.lower()

def test_wrong_password(browser):
    login_page = Log(browser)
    login_page.login("standard_user","wrong_password")
    locked = login_page.error_msg()
    assert "do not match" in locked.lower()

def test_cart_badge(browser):
    
    login_page = Log(browser)

    login_page.login("standard_user","secret_sauce")
    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"

def test_open_cart(browser):
    login_page = Log(browser)
    login_page.login("standard_user", "secret_sauce")

    cart = ProductPage(browser)
    cart.open_cart()

    heading = cart.get_cart_heading()
    assert heading == "Your Cart"

def test_cart_productcheck(browser):
    login_page = Log(browser)
    login_page.login("standard_user","secret_sauce")

    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"

    cart.open_cart()
    heading = cart.get_cart_heading()
    assert heading == "Your Cart"

    product_name = cart.get_cart_product()
    assert "Sauce Labs Backpack" in product_name


def test_removing_product(browser):
    login_page = Log(browser)
    login_page.login("standard_user","secret_sauce")

    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"

    cart.open_cart()
    heading = cart.get_cart_heading()
    assert heading == "Your Cart"

    product_name = cart.get_cart_product()
    assert "Sauce Labs Backpack" in product_name

    verifying = cart.remove_backpack()
    assert verifying is True

def test_checkout(browser):
    login_page = Log(browser)
    login_page.login("standard_user","secret_sauce")

    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"

    cart.open_cart()
    heading = cart.get_cart_heading()
    assert heading == "Your Cart"

    product_name = cart.get_cart_product()
    assert "Sauce Labs Backpack" in product_name

    checkingout = cart.checkout()
    assert  "your information" in checkingout.lower() 

def test_checkout_page(browser):
    login_page = Log(browser)
    login_page.login("standard_user","secret_sauce")

    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"

    cart.open_cart()
    heading = cart.get_cart_heading()
    assert heading == "Your Cart"

    product_name = cart.get_cart_product()
    assert "Sauce Labs Backpack" in product_name

    checkingout = cart.checkout()
    assert  "your information" in checkingout.lower() 

    co_page = CheckoutPage(browser)
    co_page.enter_form_details("nandha","t","638812")

    co_page.continue_checkout()
    verifyin_checkout = co_page.verify_checkout()
    assert "Overview" in verifyin_checkout
    print("CURRENT URL:", browser.current_url)

def test_finish_checkout(browser):
    login_page = Log(browser)
    login_page.login("standard_user","secret_sauce")

    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"

    cart.open_cart()
    heading = cart.get_cart_heading()
    assert heading == "Your Cart"

    product_name = cart.get_cart_product()
    assert "Sauce Labs Backpack" in product_name

    checkingout = cart.checkout()
    assert  "your information" in checkingout.lower() 

    co_page = CheckoutPage(browser)
    co_page.enter_form_details("nandha","t","638812")

    co_page.continue_checkout()
    verifyin_checkout = co_page.verify_checkout()
    assert "Overview" in verifyin_checkout

    co_page.finish_checkout()
    last_verify = co_page.verify_finish_action()
    assert "thank you" in last_verify.lower()

