# Create a function named find_element().
# [ ] Create a function named login().
# [ ] Use WebDriverWait for the username field.
# [ ] Log in using standard_user.
# [ ] Verify that the page heading is Products.
# [ ] Handle TimeoutException.
# [ ] Close the browser using finally.


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

def find_element(driver,username,password):
    user = WebDriverWait(driver,10).until(
        EC.visibility_of_element_located((By.ID,"user-name"))
    )
    user.send_keys(username)

    passw = driver.find_element(By.ID,"password")

    passw.send_keys(password)

    login = driver.find_element(By.ID,"login-button")

    login.click()

driver = webdriver.Chrome()

driver.maximize_window()

try:
    driver.get("https://www.saucedemo.com/")
    find_element(driver,"locked_out_user","secret_sauce")
    page_heading = driver.find_element(By.XPATH,"//span[@data-test='title']")

    if page_heading.text == "Products":
        print("heading is products")
    else:
        print("test case not passed")
except TimeoutException:
    print("element search timedout")
except NoSuchElementException:
    print("TEST PASSED: Locked-out user was rejected.")

input()




  