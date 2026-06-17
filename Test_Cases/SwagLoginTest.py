from selenium import webdriver
import time
from POM_Classes.HomePagePOM import SwagLabHomePage
from POM_Classes.LoginPagePOM import SwagLabLoginPage
from UtilityClasses.customLogger import LogGen
from UtilityClasses.readProperties import ReadConfig
from UtilityClasses.screenShot import ScreenShot


class Test_SwagLabLoginTest():

    logger = LogGen.loggen()
    def test_tc1_SwaglabLogin(self, setup):
        driver = setup
        login = SwagLabLoginPage(driver)
        login.enterUserName(ReadConfig.getAppCredentials("App Credentials", "userName",))
        self.logger.info("-UN Entered-")
        time.sleep(1)
        login.enterUserPassword(ReadConfig.getAppCredentials("App Credentials", "password"))
        self.logger.info(" - pwd - entered")
        login.clickOnLoginButton()
        self.logger.info(" - clickOnLoginButton")
        time.sleep(1)
        home = SwagLabHomePage(driver)
        actual_header = home.validateTitle()
        time.sleep(1)
        print(actual_header)
        expected_header = "Swag Labs1"
        if actual_header == expected_header:
            assert True
        else:
            ScreenShot.captureSS(driver,"test_tc1_SwaglabLogin")
            assert False



    def test_tc2_SwagLoginWithInvalidData(self, setup):
        driver = setup
        obj = SwagLabLoginPage(driver)
        obj.enterUserName("standard_user")
        obj.enterUserPassword("secret_sauce11")
        obj.clickOnLoginButton()
        Actual_error = obj.validateFailedLogin()
        Expected_error = "Epic sadface: Username and password do not match any user in this service"
        print(Actual_error)
        time.sleep(1)
        if Actual_error == Expected_error:
            assert True
        else:
            assert False
        time.sleep(1)
        