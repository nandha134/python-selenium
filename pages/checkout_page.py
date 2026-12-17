from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class CheckoutPage():
    def __init__(self,driver):
        self.driver = driver
        self.FIRSTNAME = (By.ID,"first-name") 
        self.LASTNAME = (By.ID,"last-name")
        self.POSTAL_CODE = (By.ID,"postal-code")
        self.CONTINUE = (By.ID,"continue")
        self.VERIFYING_CHECKOUT = (By.CSS_SELECTOR,'[data-test="title"]')
        self.FINISH_BUTTON = (By.ID,"finish")

    def enter_first_name(self,firstname):
        first_name = self.driver.find_element(*self.FIRSTNAME)
        first_name.send_keys(firstname) 

    def enter_last_name(self,lastname):
        last_name = self.driver.find_element(*self.LASTNAME)
        last_name.send_keys(lastname) 

    def enter_postal_code(self,postalcode):
        postal_code = self.driver.find_element(*self.POSTAL_CODE).send_keys(postalcode) 
        

    def continue_checkout(self):
        continue_button = WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable(self.CONTINUE)
        )
        continue_button.click()

    def verify_checkout(self):
        verifycheck = WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located(self.VERIFYING_CHECKOUT)
        )
        print("HEADING FOUND:", verifycheck.text)
        WebDriverWait(self.driver,10).until(
            EC.text_to_be_present_in_element(self.VERIFYING_CHECKOUT,"Overview")
        )
        return verifycheck.text

    def finish_checkout(self):
        finishing_checkout = WebDriverWait(self.driver,10).until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
        )
        finishing_checkout.click()
    def verify_finish_action(self):
        finishing_confirmation = WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR,'[data-test="complete-header"]'))
        )
        return finishing_confirmation.text
    
    
    def enter_form_details(self,firstname,lastname,postalcode):
        self.enter_first_name(firstname)
        self.enter_last_name(lastname)
        self.enter_postal_code(postalcode)
    def get_checkout_error(self):
        return self.driver.find_element(
        By.CSS_SELECTOR, '[data-test="error"]'
    ).text