from pages.courses.register_courses_page import RegisterCoursesPage
from pages.home.navigation_page import NavigationPage
from utilities.teststatus import TestStatus
from utilities.read_data import getCSVData
import unittest
import pytest
import time
from ddt import ddt, data, unpack



@pytest.mark.usefixtures("oneTimesetUp", "setUp")
@ddt
class RegisterCoursesCSVDataTests(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def objectSetup(self, oneTimesetUp):
        self.courses = RegisterCoursesPage(self.driver)
        self.ts = TestStatus(self.driver)
        self.nav = NavigationPage(self.driver)
        time.sleep(3)

    def setUp(self):
        self.nav.navigateToAllCourses()

    @pytest.mark.run(order=1)
    @data(*getCSVData("C:\\Users\\SHAZIA\\workspace_python\\letskodeit\\testdata.csv"))
    @unpack
    def test_invalidEnrollment(self, courseName, ccExp, ccCVV, ccNum):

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

