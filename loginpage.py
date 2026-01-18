
from selenium.webdriver.common.by import By

class Page:
    def __init__(self, driver):
        self.driver = driver
        self.login_button1 = (By.ID,"anonlogin")
        self.username_field = (By.CLASS_NAME,"iweb-input")
        self.password_field =(By.XPATH,"//input[@type='password']")
        self.login_button2 =(By.CLASS_NAME,"iweb-button-mask")

    def click_login1(self):
        self.driver.find_element(*self.login_button1).click()
    def enter_username(self,username):
        self.driver.find_element(*self.username_field).send_keys(usernmae)

    def enter_password(self,password):
        self.driver.find_element(*self.password_field).send_keys(password)
    
    def click_login2(self):
        self.driver.find_element(*self.login_button2).click()