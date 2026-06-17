import time
from POM_Classes.HomePagePOM import SwagLabHomePage
from Test_Cases.conftest import setup
from UtilityClasses.customLogger import LogGen
from UtilityClasses.readProperties import rawconfigParserObj, ReadConfig
from POM_Classes.LoginPagePOM import SwagLabLoginPage
from POM_Classes.CartPOM import Cart

class Test_SwagLabHomePage:
    logger = LogGen.loggen()

    def test_SwagLabHomePageVald(self, setup):
        driver = setup
        login = SwagLabLoginPage(driver)
        driver.get(ReadConfig.getAppCredentials("App Credentials", "SwagLabUrl"))
        login.enterUserName(ReadConfig.getAppCredentials("App Credentials", "username"))
        login.enterUserPassword(ReadConfig.getAppCredentials("App Credentials", "password"))
        login.clickOnLoginButton()
        time.sleep(2)
        Home = SwagLabHomePage(driver)
        actual_title = Home.validateTitle()
        if actual_title == "Swag Labs":
            assert True
        else:
            assert False


    def test_tc2_AddToCarItem(self, setup):
        driver = setup
        driver.get((ReadConfig.getAppCredentials("App Credentials", "SwagLabUrl")))
        login = SwagLabLoginPage(driver)
        login.enterUserName(ReadConfig.getAppCredentials("App Credentials", "username"))
        self.logger.info(" - enterUserName - entered")
        login.enterUserPassword(ReadConfig.getAppCredentials("App Credentials", "password"))
        self.logger.info(" - enterUserPassword - entered")
        login.clickOnLoginButton()
        self.logger.info(" - ClickOnLoginButton")
        time.sleep(2)
        home = SwagLabHomePage(driver)
        Current_title = home.validateTitle()
        actual_title =  "Swag Labs"
        if actual_title == Current_title:
            self.logger.info("  - Title is matched")
            assert True
        else:
            self.logger.info("  - Title Not matched")
            assert False
        time.sleep(5)
        textt = home.validateProdBag()
        print("details of Bag item", textt)
        time.sleep(2)
        home.AddToCart()
        self.logger.info("  -Add To Cart Success")
        cart = Cart(driver)
        cart.OpenCart()
        self.logger.info("  -Open Cart Success")
        time.sleep(2)
        bag = home.validateProdBag()
        if bag == "Sauce Labs Backpack":
            self.logger.info("  - Item is matched")
            assert True
        else:
            self.logger.info("  - Item Not matched")
            assert False
        time.sleep(2)





