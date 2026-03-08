from pages.courses.register_courses_page import RegisterCoursesPage

from utilities.teststatus import TestStatus
import unittest
import pytest
import time
from ddt import ddt, data, unpack


@pytest.mark.usefixtures("oneTimesetUp", "setUp")
@ddt
class RegisterCoursesTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def objectSetup(self, oneTimesetUp):
        self.courses = RegisterCoursesPage(self.driver)
        self.ts = TestStatus(self.driver)
        time.sleep(3)

    @pytest.mark.run(order=1)
    @data(("JavaScript for beginners", "0127", "465", "2014 2345 6789 1234"),("Rest API Automation With Rest Assured", "0228", "789", "1234 5678 9012 3456"))
    @unpack
    def test_invalidEnrollment(self, courseName, ccExp, ccCVV, ccNum):
        self.courses.clickAllCourses()
        time.sleep(3)
        self.courses.enterCourseName(courseName)
        time.sleep(5)
        self.courses.selectCourseToEnroll(courseName)
        time.sleep(3)
        self.courses.enrollCourse(exp=ccExp, cvv=ccCVV, num= ccNum)
        time.sleep(3)
        result = self.courses.verifyEnrollFailed1()
        time.sleep(3)
        self.ts.markFinal("test_invalidEnrollment", result, "Enrollment verification failed")
        self.courses.clickAllCourses()

