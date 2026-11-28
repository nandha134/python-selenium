
from selenium import webdriver

# Create Chrome browser
driver = webdriver.Chrome()

# Open SauceDemo website
driver.get("https://www.saucedemo.com/")

# Print page title
print(driver.title)

# Close browser
driver.quit()
