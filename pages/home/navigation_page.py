from selenium import webdriver
from selenium.webdriver.common.by import By
from base.selenium_driver import SeleniumDriver
from base.basepage import BasePage
import utilities.custom_logger as cl
import logging

class NavigationPage(BasePage):

    log = cl.customLogger(logging.DEBUG)

    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    _all_courses = "ALL COURSES"
    _home = "HOME"
    _user_icon = "//img[@class = 'zl-navbar-rhs-img ']"

    def navigateToAllCourses(self):
        self.elementClick(locator=self._all_courses, locatorType="link")

    def navigateToHome(self):
        self.elementClick(locator=self._home, locatorType= "link")

    def navigateToUserIcon(self):
        self.elementClick(locator=self._user_icon, locatorType="xpath")







