import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions  as EC

driver = webdriver.Chrome()

driver.get("https://open.spotify.com/")
driver.maximize_window()

login = WebDriverWait(driver,20).until(
    EC.element_to_be_clickable(
        (By.XPATH,"//button[@data-testid='signup-button']")
    )
)

login.click()

email = WebDriverWait(driver,20).until(
     EC.visibility_of_element_located(
         (By.XPATH,'//input[@placeholder="name@domain.com"]')
      )
)

email.send_keys("iblamenandha@gmail.com")

input("Press Enter to close the browser...")
driver.quit()




