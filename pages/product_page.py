from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class ProductPage():
    def __init__(self,driver):
        self.driver = driver 
        self.ADD_CART = (By.ID,"add-to-cart-sauce-labs-backpack")
        self.CART_BADGE = (By.CSS_SELECTOR,'[data-test="shopping-cart-badge"]')

    def add_backpack(self):
        addcart = WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable(self.ADD_CART)
        )
        addcart.click()

    def get_cart_count(self):
        get_cart = WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located(self.CART_BADGE)
        )
        return get_cart.text
    def addingcart(self):
        self.add_backpack()
        return self.get_cart_count()

    