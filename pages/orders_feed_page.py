from pages.base_page import BasePage
from locators import OrdersFeedLocators

class OrdersFeedPage(BasePage):
    def get_all_time_count(self):
        return self.get_text(OrdersFeedLocators.ORDERS_COUNT_ALL_TIME)

    def get_today_count(self):
        return self.get_text(OrdersFeedLocators.ORDERS_COUNT_TODAY)

    def get_orders_in_progress(self):
        return self.find_elements(OrdersFeedLocators.ORDERS_IN_PROGRESS)
