import pytest
from selenium import webdriver
from base.webdriverfactory import WebDriverFactory
from pages.home.login_page import LoginPage

@pytest.fixture()
def setUp():
    print("Running method level setUp")
    yield
    print("Running method level tearDown")

# we are passing the fixture browser,osType  inside the fixture oneTimesetUp
@pytest.fixture(scope="class")
def oneTimesetUp(request,browser):
    print("Running one time setUp")
    wdf = WebDriverFactory(browser)
    driver = wdf.getWebDriverInstance()
    lp = LoginPage(driver)
    lp.login("test@email.com", "abcabc")

    if request.cls is not None:
        request.cls.driver = driver

    yield driver
    #driver.quit()
    print("Running one time tearDown")

# we are defining a method for options browser and os Type
def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--osType", help ="Type of operating system")

# creating pytest fixtures for each option
@pytest.fixture(scope="session")
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture(scope="session")
def osType(request):
    return request.config.getoption("--osType")