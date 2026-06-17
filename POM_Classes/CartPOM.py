from selenium.webdriver.common.by import By
from selenium import webdriver

class Cart:

    ClickOnCart = "//a[@class='shopping_cart_link']"

    def __init__(self,driver):
        self.driver = driver


    def OpenCart(self):
        self.driver.find_element(By.XPATH, self.ClickOnCart).click()