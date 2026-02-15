from pages.base_page import BasePage
from locators import MainPageLocators
import logging

class MainPage(BasePage):
    def go_to_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)
        logging.info("Переход в конструктор")

    def go_to_orders_feed(self):
        self.click(MainPageLocators.ORDERS_FEED_BUTTON)
        logging.info("Переход в ленту заказов")

