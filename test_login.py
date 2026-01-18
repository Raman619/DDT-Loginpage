from selenium import webdriver

import time
from loginpage import Page

driver =webdriver.Chrome()
driver.get("https://www.daraz.com.np/")

login_page =  Page(driver)
login_page.click_login1()
login_page.enter_usernmae("shrestharaman041@gmail.com")
login_page.enter_password("Penguin619@")
login_page.click_login2()

time.sleep(3)
assert "#?" in driver.current_url
print(" Login Successful - Test passed")


driver.quit()