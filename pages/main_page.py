from pages.base_page import BasePage
from locators import MainPageLocators
import logging
from config import BASE_URL
import allure

class MainPage(BasePage):
    
    @allure.step("Открытие главной страницы")
    def open(self):
        self.browser.get(BASE_URL)
        logging.info("Открыта главная страница")
        
    @allure.step("Проверка заголовка страницы")
    def check_page_title(self):
        return self.browser.title
        
    @allure.step("Проверка видимости кнопки конструктора")
    def is_constructor_button_visible(self):
        return self.wait_for_element(MainPageLocators.CONSTRUCTOR_BUTTON).is_displayed()
        
    @allure.step("Переход в конструктор")
    def go_to_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)
        logging.info("Переход в конструктор")

    @allure.step("Переход в ленту заказов")
    def go_to_orders_feed(self):
        self.click(MainPageLocators.ORDERS_FEED_BUTTON)
        logging.info("Переход в ленту заказов")
        
    @allure.step("Переход в ленту заказов через URL")
    def navigate_to_orders(self):
        self.browser.get(BASE_URL + "/orders")
        logging.info("Переход в ленту заказов через URL")


