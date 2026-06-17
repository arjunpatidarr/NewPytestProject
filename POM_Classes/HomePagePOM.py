from selenium.webdriver.common.by import By

class  SwagLabHomePage:

    #step 1 declare locatore globally
    title = "//div[text()='Swag Labs']"
    prod_bag = "//div[text()='Sauce Labs Backpack']"
    AddToCartBag = "//button[text()='Add to cart']"

    #initailaize of webdriver object

    def __init__(self,driver):
        self.driver = driver

    #perform Actions

    def  validateTitle(self):
        header = self.driver.find_element(By.XPATH,self.title).text
        return header

    def validateProdBag(self):
        bag = self.driver.find_element(By.XPATH, self.prod_bag).text
        return bag

    def AddToCart(self):
        self.driver.find_element(By.XPATH, self.AddToCartBag).click()