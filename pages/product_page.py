from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class ProductPage():
    def __init__(self,driver):
        self.driver = driver 
        self.ADD_CART = (By.ID,"add-to-cart-sauce-labs-backpack")
        self.CART_BADGE = (By.CSS_SELECTOR,'[data-test="shopping-cart-badge"]')
        self.CART_PRODUCTS = (By.CSS_SELECTOR,'[data-test="shopping-cart-link"]')
        self.PRODUCT_IN_CART = (By.CSS_SELECTOR,'[data-test="inventory-item-name"]')
        self.REMOVE_PRODUCT = (By.ID,"remove-sauce-labs-backpack")
        self.CHECKOUT_BUTTON = (By.ID,"checkout") 
        self.HEADING_OF_CHECKOUT = (By.CLASS_NAME,"title")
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

    def open_cart(self):
        cart_icon = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CART_PRODUCTS)
        )
        cart_icon.click()

        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.CSS_SELECTOR, '[data-test="title"]'), "Your Cart"
            )
        )
    def get_cart_heading(self):
        heading = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '[data-test="title"]')
            )
        )
        return heading.text
    def get_cart_product(self):
        product_in_cart = WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located(self.PRODUCT_IN_CART)
        )
        return product_in_cart.text
    def remove_backpack(self):
        remove_product = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.REMOVE_PRODUCT)
        )
        remove_product.click()

        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(self.REMOVE_PRODUCT)
        )

        return True
    def checkout(self):
        check = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        check.click()

        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(
                self.HEADING_OF_CHECKOUT,
                "Checkout: Your Information"
            )
        )

        return self.driver.find_element(
            *self.HEADING_OF_CHECKOUT
        ).text

        
