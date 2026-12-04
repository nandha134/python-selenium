from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

driver.get("https://www.saucedemo.com/")

# Login
wait.until(
    EC.visibility_of_element_located((By.ID, "user-name"))
).send_keys("standard_user")

driver.find_element(By.ID, "password").send_keys("secret_sauce")

driver.find_element(By.ID, "login-button").click()

# Wait for products page
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# Locate Backpack's Add to cart button using XPath
backpack_button = driver.find_element(
    By.XPATH,
    "//div[normalize-space()='Sauce Labs Backpack']"
    "/ancestor::div[@class='inventory_item']//button"
)

backpack_button.click()

# Verify cart count
cart = wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, ".shopping_cart_badge")
        
    )
)

print("Items in cart:", cart.text)

input("Press Enter to close browser...")
driver.quit()