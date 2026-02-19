from pages.base_page import BasePage
from locators import OrdersFeedLocators
import logging
from selenium.webdriver.support import expected_conditions as EC
from config import BASE_URL
from selenium.webdriver.common.by import By
import allure

class OrdersFeedPage(BasePage):
    
    @allure.step("Ожидание загрузки ленты заказов")
    def wait_for_orders_feed(self):
        self.wait_for_element(OrdersFeedLocators.ORDERS_COUNT_ALL_TIME)
        logging.info("Ожидание загрузки ленты заказов")
        
    @allure.step("Получение количества заказов за всё время")
    def get_all_time_count(self):
        count = self.get_text(OrdersFeedLocators.ORDERS_COUNT_ALL_TIME)
        logging.info(f"Получено количество заказов за всё время: {count}")
        return count
        
    @allure.step("Получение количества заказов за сегодня")
    def get_today_count(self):
        count = self.get_text(OrdersFeedLocators.ORDERS_COUNT_TODAY)
        logging.info(f"Получено количество заказов за сегодня: {count}")
        return count
        
    @allure.step("Получение заказов в работе")
    def get_orders_in_progress(self):
        orders = self.find_elements(OrdersFeedLocators.ORDERS_IN_PROGRESS)
        logging.info(f"Получены заказы в работе: {len(orders)}")
        return orders
        
    @allure.step("Получение текста элемента")
    def get_element_text(self, locator):
        return self.wait_for_element(locator).text
        
    @allure.step("Поиск элементов по локатору")
    def find_elements(self, locator):
        return self.wait.until(
            EC.presence_of_all_elements_located(locator)
        )

class OrdersPage(BasePage):
    
    @allure.step("Открытие страницы ленты заказов")
    def open(self):
        self.browser.get(BASE_URL + "/orders")
        logging.info("Открыта страница ленты заказов")
        
    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self):
        self.wait_for_element(OrdersFeedLocators.ORDERS_COUNT_ALL_TIME)
        logging.info("Страница загружена")
        
    @allure.step("Получение общего количества заказов")
    def get_all_time_orders(self):
        count = self.get_text(OrdersFeedLocators.ORDERS_COUNT_ALL_TIME)
        logging.info(f"Получено общее количество заказов: {count}")
        return count
        
    @allure.step("Получение количества заказов за сегодня")
    def get_today_orders(self):
        count = self.get_text(OrdersFeedLocators.ORDERS_COUNT_TODAY)
        logging.info(f"Получено количество заказов за сегодня: {count}")
        return count
        
    @allure.step("Ожидание секции заказов в работе")
    def wait_for_in_progress_section(self):
        self.wait_for_element(OrdersFeedLocators.ORDERS_IN_PROGRESS)
        logging.info("Секция заказов в работе загружена")
        
    @allure.step("Получение заказов в работе")
    def get_in_progress_orders(self):
        orders = self.find_elements(OrdersFeedLocators.ORDERS_IN_PROGRESS)
        logging.info(f"Получены заказы в работе: {len(orders)}")
        return orders
        
    @allure.step("Получение статуса заказа")
    def get_order_status(self, order_element):
        status = order_element.find_element(By.XPATH, ".//p[contains(text(), 'В работе')]").text
        logging.info(f"Статус заказа: {status}")
        return status
        
    @allure.step("Проверка видимости счетчика за всё время")
    def is_all_time_counter_visible(self):
        is_visible = self.is_element_visible(OrdersFeedLocators.ORDERS_COUNT_ALL_TIME)
        logging.info(f"Счетчик за всё время виден: {is_visible}")

    @allure.step("Проверка видимости счетчика за сегодня")    
    def is_today_counter_visible(self):
        is_visible = self.is_element_visible(OrdersFeedLocators.ORDERS_COUNT_TODAY)
        logging.info(f"Счетчик за сегодня виден: {is_visible}")
        return is_visible
        
    @allure.step("Проверка видимости секции заказов")
    def is_in_progress_section_visible(self):
        is_visible = self.is_element_visible(OrdersFeedLocators.ORDERS_IN_PROGRESS)
        logging.info(f"Секция заказов в работе видна: {is_visible}")
        return is_visible
