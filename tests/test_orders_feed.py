import pytest
from config import BASE_URL
import allure
from pages.orders_feed_page import OrdersPage  

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка счетчиков заказов")
def test_orders_counters(browser):
    orders_page = OrdersPage(browser)
    
    with allure.step("Открытие страницы ленты заказов"):
        orders_page.open()
    
    with allure.step("Ожидание загрузки ленты заказов"):
        orders_page.wait_for_page_load()
    
    with allure.step("Проверка общего количества заказов"):
        total_orders = orders_page.get_all_time_orders()
        assert int(total_orders) >= 0
        
    with allure.step("Проверка количества заказов за сегодня"):
        today_orders = orders_page.get_today_orders()
        assert int(today_orders) >= 0

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка заказов в работе")
def test_order_in_progress(browser):
    orders_page = OrdersPage(browser)
    
    with allure.step("Открытие страницы"):
        orders_page.open()
    
    with allure.step("Ожидание секции заказов в работе"):
        orders_page.wait_for_in_progress_section()
    
    with allure.step("Проверка статусов заказов"):
        orders = orders_page.get_in_progress_orders()
        
        for order in orders:
            status = orders_page.get_order_status(order)
            assert status == "В работе"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка элементов ленты заказов")
def test_orders_feed_elements(browser):
    orders_page = OrdersPage(browser)
    
    with allure.step("Открытие страницы"):
        orders_page.open()
    
    with allure.step("Проверка загрузки счетчиков"):
        orders_page.wait_for_counters_load()
        
    with allure.step("Проверка наличия всех элементов"):
        assert orders_page.is_all_time_counter_visible()
        assert orders_page.is_today_counter_visible()
        assert orders_page.is_in_progress_section_visible()
