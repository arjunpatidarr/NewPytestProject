from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


#declare class name with page name
class  SwagLabLoginPage:

     #Step1 --> declare locators globally

     userName = "//input[@id='user-name']"
     userPassword = "//input[@id='password']"
     loginButton = "//input[@id='login-button']"
     FailedLoginError = "//h3[contains(text(),'Username and password do not match')]"

     #Step 2 --> initialization of webdriver object

     def __init__(self,driver):
         self.driver = driver  #class variable == local variable

     #step 3 --> perform Action -- jitne locator utne methods create krenge actions perform krne ke liye

     def enterUserName(self,Unvalue):
         self.driver.find_element(By.XPATH, self.userName).send_keys(Unvalue)

     def enterUserPassword(self, Pwdvalue):
         self.driver.find_element(By.XPATH, self.userPassword).send_keys(Pwdvalue)

     def clickOnLoginButton(self):
         self.driver.find_element(By.XPATH, self.loginButton).click()

     def validateFailedLogin(self):
         ErrorMessage = self.driver.find_element(By.XPATH, self.FailedLoginError).text
         return ErrorMessage
