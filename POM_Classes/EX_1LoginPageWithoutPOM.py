from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


def TC_1_LoginWithCorrectCredentials():

    driver = webdriver.Edge()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
    sleep(1)
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys("secret_sauce")
    sleep(1)
    driver.find_element(By.XPATH, "//input[@id='login-button']").click()
    sleep(2)
    ActualHeader = driver.find_element(By.XPATH, "//div[text()='Swag Labs']").text
    ExpectedHeader = "Swag Labs"
    if ActualHeader == ExpectedHeader:
        print("Login Successful")
    else:
        print("Login Unsuccessful")

TC_1_LoginWithCorrectCredentials()


def TC_2_LoginWithWrongCredentials():

    driver = webdriver.Edge()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("Arjun_Patidar")
    sleep(1)
    driver.find_element(By.XPATH, "//input[@id='password']").send_keys("SecretSauce")
    sleep(1)
    driver.find_element(By.XPATH, "//input[@id='login-button']").click()
    sleep(2)
    ActualErrorMessage = driver.find_element(By.XPATH, "//h3[contains(text(),'Username and password do not match')]").text
    ExpectedErrorMessage = "Epic sadface: Username and password do not match any user in this service"
    if ActualErrorMessage == ExpectedErrorMessage:
        print("Login Unsuccessful")
    else:
        print("Error message is not correct")
    sleep(1)

TC_2_LoginWithWrongCredentials()