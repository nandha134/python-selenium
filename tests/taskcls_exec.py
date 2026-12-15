from pages.taskclass import Log
from pages.product_page import ProductPage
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

def test_products(browser):
    
    login_page = Log(browser)

    login_page.login("standard_user","secret_sauce")
    cart = ProductPage(browser)
    badge_number = cart.addingcart()
    assert badge_number == "1"