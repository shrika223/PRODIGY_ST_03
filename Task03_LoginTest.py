from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

# Positive Test Case - Valid Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
assert "inventory.html" in driver.current_url

# Negative Test Case - Invalid Credentials
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("wrong_user")
driver.find_element(By.ID, "password").send_keys("wrong_pass")
driver.find_element(By.ID, "login-button").click()
error = driver.find_element(By.CSS_SELECTOR, ".error-message-container").text
assert "Epic sadface" in error

# Negative Test Case - Empty Fields
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "login-button").click()
error = driver.find_element(By.CSS_SELECTOR, ".error-message-container").text
assert "Username is required" in error

# Negative Test Case - Locked Out User
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
error = driver.find_element(By.CSS_SELECTOR, ".error-message-container").text
assert "locked out" in error

driver.quit()
