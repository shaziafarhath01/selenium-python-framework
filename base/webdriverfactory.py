"""
@package base
WebDriver Factory class Implementation
It creates a webdriver instance based on browser configurations
Example:
    wdf = WebDriverFactory(browser)
    wdf.getWebDriverInstance()
"""
import traceback
from selenium import webdriver

class WebDriverFactory():
    def __init__(self, browser):
        """
        Inits WebDriverFactory Class
        Returns:
        None
        """
        self.browser = browser
        """
        set chrome driver and iexplorer environment based on OS
        chromedriver = "C:/.../chromedriver.exe"
        os.environ["webdriver.chrome.driver"] = chromedriver
        self.driver = webdriver.Chrome(chromedriver)
        PREFERRED: Set the path on the machine where browser will be executed 
        """
    def getWebDriverInstance(self):
         """
         Get webdriver instance based on the browser configuration
         Returns:
        'WebDriver Instance'
         """
         baseUrl = "https://www.letskodeit.com/"
         if self.browser == "edge":
             driver = webdriver.Edge()
         elif self.browser == "firefox":
             driver = webdriver.Firefox()
         elif self.browser == "chrome":
             driver = webdriver.Chrome()
         else:
            driver = webdriver.Firefox()

            # setting driver implicit wait out for an element
         driver.implicitly_wait(3)
           #maximize the window
         driver.maximize_window()
            #loading browser with App URL
         driver.get(baseUrl)
         return driver