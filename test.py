




from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#open browser
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.daraz.com.np/")
time.sleep(3)
driver.find_element(By.ID, "anonLogin").click()
time.sleep(3)

driver.find_element(By.CLASS_NAME,"iweb-input").send_keys("shrestharaman041@gmail.com")
driver.find_element(By.XPATH,"//input[@type='password']").send_keys("Penguin619@")
driver.find_element(By.CLASS_NAME,"iweb-button-mask").click()
time.sleep(5)
assert driver.current_url == "https://www.daraz.com.np/#?"

