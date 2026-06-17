import time

from selenium import webdriver

from POM_Classes.HomePagePOM import SwagLabHomePage
from POM_Classes.LoginPagePOM import SwagLabLoginPage


def SwagLabLogin():

    driver = webdriver.Edge()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    login = SwagLabLoginPage(driver)
    login.enterUserName("standard_user")
    login.enterUserPassword("secret_sauce")
    login.clickOnLoginButton()
    home =  SwagLabHomePage(driver)
    actual_header = home.validateTitle()
    expected_header = "Swag Labs"
    if actual_header == expected_header:
        print("Successfully logged in")
    else:
        print("Failed to log in")

SwagLabLogin()

def SwagLabLoginFailed():
    driver = webdriver.Edge()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    driver.implicitly_wait(2)
    obj = SwagLabLoginPage(driver)
    obj.enterUserName("standard_user")
    obj.enterUserPassword("secret_sauce11")
    obj.clickOnLoginButton()
    Actual_error = obj.validateFailedLogin()
    Expected_error = "Epic sadface: Username and password do not match any user in this service"
    print(Actual_error)
    time.sleep(2)
    if Actual_error == Expected_error:
        print("error message is correct")
    else:
        print("error message is incorrect")
    time.sleep(2)

SwagLabLoginFailed()


