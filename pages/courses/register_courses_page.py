import utilities.custom_logger as cl
from selenium.webdriver.common.by import By
import logging
from base.basepage import BasePage
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import *

class RegisterCoursesPage(BasePage):
    log = cl.customLogger(logging.DEBUG)
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    #Locators
    _link_AllCourses = "//a[@href = '/courses' and contains(text(), 'ALL COURSES')]"
    _search_box = "//input[@id='search']"
    _search_button = "//button[@class = 'find-course search-course']"
    #_course = "//h4[@class='dynamic-heading' and normalize-space()='JavaScript for beginners']"
    _course = "//div[contains(@class,'zen-course-list') and contains(.,'{0}')]"
    _enroll_button = "//button[contains(@class,'btn-enroll')]"
    __cc_num ="//input[@name ='cardnumber']"
    __cc_exp = "//input[@name='exp-date']"
    __cc_cvv = "//input[@name = 'cvc']"
    _submit_enroll = "//button[normalize-space()='Buy']"
    _enroll_error_message = "//div[@class = 'card-errors has-error']//span"
    # card_number_iframe ="//iframe[@title='Secure card number input frame']"
    # exp_number_iframe="//iframe[@title='Secure expiration date input frame']"
    # cvv_number_iframe="//iframe[@title= 'Secure CVC input frame']"

        ##Methods

    def clickAllCourses(self):
        self.elementClick(self._link_AllCourses, locatorType= "xpath")



    def enterCourseName(self, name):
        self.sendKeys(name, locator = self._search_box, locatorType="xpath")
        self.elementClick(locator=self._search_button, locatorType= "xpath")



    def selectCourseToEnroll(self, courseName):
        self.elementClick( locator= self._course.format(courseName), locatorType= "xpath")

    def clickOnEnrollButton(self):
        self.elementClick(locator=self._enroll_button, locatorType="xpath")

    # def switch_to_card_frame(self):
    #     wait = WebDriverWait(self.driver, 20)
    #     self.driver.switch_to.default_content()
    #     frame = wait.until(
    # EC.presence_of_element_located((By.XPATH, "//iframe[@title='Secure card number input frame']")))
    #     self.driver.switch_to.frame(frame)


    def enterCardNum(self, num):
        #self.switchToFrame(name="__privateStripeFrame3453")
        time.sleep(6)
        self.SwitchFrameByIndex(self.__cc_num, locatorType= "xpath")
        self.sendKeysWhenReady(num, locator=self.__cc_num, locatorType="xpath")
        self.driver.switch_to.default_content()

    #def switch_to_expiry_frame(self):

        #frame1 = self.driver.find_element(By.XPATH, "//iframe[@title='Secure expiration date input frame']")
        #self.driver.switch_to.frame(frame1)

    def enterCardExp(self, exp):
        #self.switchToFrame(name="__privateStripeFrame3455")
        time.sleep(10)
        self.SwitchFrameByIndex(self.__cc_exp, locatorType="xpath")
        self.sendKeysWhenReady(exp, locator=self.__cc_exp, locatorType="xpath")
        self.switchToDefaultContent()

    # def switch_to_cvv_frame(self):
    #     wait = WebDriverWait(self.driver, 20)
    #     self.driver.switch_to.default_content()
    #     frame2 = wait.until(
    # EC.presence_of_element_located((By.XPATH, "//iframe[@title='Secure CVC input frame']")))
    #     self.driver.switch_to.frame(frame2)


    def enterCardCVV(self, cvv):
        #self.switchToFrame(name="__privateStripeFrame3454")
        time.sleep(10)
        self.SwitchFrameByIndex(self.__cc_cvv, locatorType="xpath")
        self.sendKeysWhenReady(cvv, locator=self.__cc_cvv, locatorType="xpath")
        self.switchToDefaultContent()


    def clickEnrollSubmitButton(self):
        self.elementClick(locator = self._submit_enroll, locatorType="xpath")


    def enterCreditCardInformation(self, exp, cvv, num):
        #self.switch_to_expiry_frame()
        self.enterCardExp(exp)
        time.sleep(5)
        #self.switch_to_cvv_frame()
        time.sleep(5)
        self.enterCardCVV(cvv)
        #self.switch_to_card_frame()
        time.sleep(5)
        self.enterCardNum(num)

    def enrollCourse(self, exp="", cvv="", num=""):
         self.clickOnEnrollButton()
         self.webScroll(direction="down")
         time.sleep(5)
         self.enterCreditCardInformation(exp, cvv, num)
         time.sleep(3)
         self.clickEnrollSubmitButton()

    def verifyEnrollFailed(self):
        messageElement = self.waitforElement(self._enroll_error_message, locatorType="xpath")
        result = self.isElementDisplayed(element=messageElement)
        return result

    def verifyEnrollFailed1(self):
        result = self.isEnabled(locator=self._submit_enroll, locatorType="xpath")
        return not result



