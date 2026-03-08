"""
package utilities
Checkpoint class implementation
It provides functionality to assert the result

Example:self.check_point.markFinal("Test Name", result, "Message")
"""

from base.selenium_driver import SeleniumDriver
import utilities.custom_logger as cl
import logging
import time
import os

class TestStatus(SeleniumDriver):

    log = cl.customLogger(logging.INFO)

    def __init__(self, driver):
        """
        Inits Checkpoint class
        """
        super(TestStatus,self).__init__(driver)
        self.resultList = []

    def setResult(self,result, resultMessage):
        try:
            if result is not None:
                if result:
                    self.resultList.append("PASS")
                    self.log.info("### VERIFICATON SUCCESSFUL :: + " + resultMessage)
                else:
                    self.resultList.append("FAIL")
                    self.log.error("### VERIFICATON FAILED :: + " + resultMessage)
                    self.screenShot(resultMessage)
            else:
                self.resultList.append("FAIL")
                self.log.error("### VERIFICATON FAILED :: + " + resultMessage)
                self.screenShot(resultMessage)
        except:
            self.resultList.append("FAIL")
            self.log.error("### EXCEPTION OCCURED!!!")
            self.screenShot(resultMessage)


    def mark(self, result, resultMessage):
        """
        Mark the result of the verification point in a test case
        """
        self.setResult(result, resultMessage)

    def markFinal(self,testname, result, resultMessage):
        """
        Mark the final result of the verification point in a test case
        this needs to be called atleast once in a test case
        This should be final test status of the test case
        """
        self.setResult(result, resultMessage)
        if "FAIL" in self.resultList:
            self.log.error(testname + "##TEST FAILED")
            self.resultList.clear()
            assert True == False
        else:
            self.log.info(testname + "## TEST SUCCESSFUL")
            self.resultList.clear()
            assert True == True