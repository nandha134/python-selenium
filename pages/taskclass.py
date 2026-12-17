from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class Log():

    def __init__(self,driver):
        self.driver = driver
        self.USERNAME    = (By.ID,"user-name")
        self.PASSWORD    = (By.ID,"password")
        self.LOGIN_CLICK = (By.ID,"login-button")

    def user_name(self,username):
        self.driver.find_element(*self.USERNAME).send_keys(username)

    def pass_word(self,password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def log(self):
        self.driver.find_element(*self.LOGIN_CLICK).click()

    def error_msg(self):
        locked = WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
        )
        return locked.text
         
    def get_heading(self):
        heading = WebDriverWait(self.driver,10).until(
            EC.visibility_of_element_located((By.XPATH,'//*[@id="header_container"]/div[2]/span'))
        )
        return heading.text
    def get_error(self):
        error = self.driver.find_element(By.CSS_SELECTOR, '[data-test="error"]')
        return error.text   
    def login(self,username,password):
        self.user_name(username)
        self.pass_word(password)
        self.log()
