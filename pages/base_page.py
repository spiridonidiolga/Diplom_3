from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        logging.basicConfig(level=logging.INFO)

    def open(self, url):
        self.driver.get(url)
        logging.info(f"Открыта страница: {url}")

    def wait_for_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def get_element_text(self, locator):
        return self.wait_for_element(locator).text

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        element.click()
        logging.info(f"Нажать элемент: {locator}")

    def is_element_visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except:
            return False

