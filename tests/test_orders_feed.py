import pytest
from config import BASE_URL
import allure
from pages.orders_feed_page import OrdersPage
from pages.constructor_page import ConstructorPage
from pages.main_page import MainPage
  

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка перехода в конструктор")
def test_constructor_link(browser):
    main_page = MainPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
        
    with allure.step("Переход в конструктор"):
        main_page.click_constructor_link()
        
    with allure.step("Проверка перехода"):
        assert main_page.is_constructor_opened(), "Переход в конструктор не состоялся"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка перехода в ленту заказов")
def test_orders_feed_link(browser):
    main_page = MainPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
        
    with allure.step("Переход в ленту заказов"):
        main_page.click_orders_feed_link()
        
    with allure.step("Проверка перехода"):
        assert main_page.is_orders_feed_opened(), "Переход в ленту заказов не состоялся"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка открытия всплывающего окна ингредиента")
def test_open_ingredient_popup(browser):
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие конструктора"):
        constructor_page.open()
        
    with allure.step("Клик на ингредиент"):
        constructor_page.click_ingredient()
        
    with allure.step("Проверка появления окна"):
        assert constructor_page.is_popup_visible(), "Всплывающее окно не открылось после клика на ингредиент"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка закрытия всплывающего окна")
def test_close_ingredient_popup(browser):
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие конструктора"):
        constructor_page.open()
        
    with allure.step("Открытие всплывающего окна"):
        constructor_page.open_ingredient_popup()
        
    with allure.step("Закрытие окна через крестик"):
        constructor_page.click_close_button()
        
    with allure.step("Проверка закрытия окна"):
        assert not constructor_page.is_popup_visible(), "Всплывающее окно не закрылось после клика на крестик"


@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка счетчика ингредиентов")
def test_ingredient_counter(browser):
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие конструктора"):
        constructor_page.open()
        
    with allure.step("Получение начального значения счетчика"):
        initial_count = constructor_page.get_ingredient_counter()
        
    with allure.step("Добавление ингредиента"):
        constructor_page.add_ingredient()
        
    with allure.step("Проверка обновления счетчика"):
        updated_count = constructor_page.get_ingredient_counter()
        assert int(updated_count) == int(initial_count) + 1, \
            "Счетчик ингредиентов не обновился после добавления"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка счетчика заказов за всё время")
def test_all_time_orders_counter(browser):
    orders_page = OrdersPage(browser)
    
    with allure.step("Получение начального значения счетчика"):
        total_before = orders_page.get_all_time_orders()
        
    with allure.step("Создание тестового заказа"):
        orders_page.create_test_order()
        
    with allure.step("Проверка обновления общего счетчика"):
        total_after = orders_page.get_all_time_orders()
        assert int(total_after) == int(total_before) + 1, \
            f"Счетчик всех заказов не увеличился. Было: {total_before}, стало: {total_after}"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка счетчика заказов за сегодня")
def test_today_orders_counter(browser):
    orders_page = OrdersPage(browser)
    
    with allure.step("Получение начального значения счетчика"):
        today_before = orders_page.get_today_orders()
        
    with allure.step("Создание тестового заказа"):
        orders_page.create_test_order()
        
    with allure.step("Проверка обновления счетчика за сегодня"):
        today_after = orders_page.get_today_orders()
        assert int(today_after) == int(today_before) + 1, \
            f"Счетчик сегодняшних заказов не увеличился. Было: {today_before}, стало: {today_after}"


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

