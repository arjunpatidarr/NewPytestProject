from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep


def  TC_01_LoginToSwagLabAndLogout():

    driver = webdriver.Edge()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    driver.implicitly_wait(5)
    driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys("standard_user")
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
    driver.find_element(By.XPATH, "//button[@type='button']").click()
    sleep(2)
    driver.find_element(By.XPATH, "//a[text()='Logout']").click()
    sleep(2)
    current_url = driver.current_url
    actual_url = "https://www.saucedemo.com/"
    if current_url == actual_url:
        print("Logout Successful")
    else:
        print("Logout UnSuccessful")
    sleep(1)

TC_01_LoginToSwagLabAndLogout()