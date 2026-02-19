import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.config.getoption("--browser")
    
    if browser_name == "chrome":
        driver = webdriver.Chrome(service=ChromeDriverManager().install())
    elif browser_name == "firefox":
       
        driver = webdriver.Firefox(service=GeckoDriverManager().install())
    else:
        raise ValueError("Unsupported browser")
        
    driver.maximize_window()
    yield driver
    driver.quit()

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Choose browser: chrome or firefox"
    )
