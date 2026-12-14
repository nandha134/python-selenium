from pages.taskclass import Log

def test_login(browser):
    login_page = Log(browser)

    login_page.login("standard_user","secret_sauce")

def test_login2(browser):
    login_page = Log(browser)
    login_page.login("locked_out_user","secret_sauce")