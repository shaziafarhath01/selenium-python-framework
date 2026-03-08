from pages.courses.register_courses_page import RegisterCoursesPage
from utilities.teststatus import TestStatus
import unittest
import pytest
import time

@pytest.mark.usefixtures("oneTimesetUp", "setUp")
class RegisterCoursesTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def objectSetup(self, oneTimesetUp):
        self.courses = RegisterCoursesPage(self.driver)
        self.ts = TestStatus(self.driver)
        time.sleep(3)

    @pytest.mark.run(order=1)
    def test_invalidEnrollment(self):
        self.courses.clickAllCourses()
        time.sleep(3)
        self.courses.enterCourseName("javascript")
        time.sleep(5)
        self.courses.selectCourseToEnroll("JavaScript for beginners")
        time.sleep(3)
        self.courses.enrollCourse(exp="01/27", cvv="465", num= "2012 1234 5678 3456")
        time.sleep(3)
        result = self.courses.verifyEnrollFailed1()
        time.sleep(3)
        self.ts.markFinal("test_invalidEnrollment", result, "Enrollment verification failed")