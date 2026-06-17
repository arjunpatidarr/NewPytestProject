import pytest
from selenium import webdriver

from UtilityClasses.readProperties import ReadConfig


@pytest.fixture
def setup():
    driver = webdriver.Edge()
    #driver.get("https://www.saucedemo.com/")
    driver.get(ReadConfig.getAppCredentials("App Credentials", "SwagLabUrl" ))
    driver.maximize_window()
    driver.implicitly_wait(5)
    return driver
