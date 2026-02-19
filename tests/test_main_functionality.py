import pytest
from pages.main_page import MainPage
from pages.orders_feed_page import OrdersPage
from pages.constructor_page import ConstructorPage
import allure
from config import BASE_URL

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка перехода к конструктору")
def test_navigate_to_constructor(browser):
    main_page = MainPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
        
    with allure.step("Проверка URL и заголовка"):
        assert main_page.browser.current_url == BASE_URL
        assert main_page.check_page_title() == "Ожидаемое название"
    
    with allure.step("Проверка наличия кнопки конструктора"):
        assert main_page.is_constructor_button_visible()

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка ленты заказов")
def test_navigate_to_orders_feed(browser):
    main_page = MainPage(browser)
    orders_page = OrdersPage(browser)
    
    with allure.step("Переход к ленте заказов"):
        main_page.navigate_to_orders()
    
    with allure.step("Ожидание появления ленты заказов"):
        orders_page.wait_for_orders_feed()
    
    
    all_time_orders = orders_page.get_all_time_orders()
    today_orders = orders_page.get_today_orders()
    assert all_time_orders != ""
    assert today_orders != ""

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка начального состояния попапа")
def test_popup_initial_state(browser):
    main_page = MainPage(browser)
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
    
    with allure.step("Проверка, что попап изначально не виден"):
        assert not constructor_page.is_popup_visible(), "Поп-ап должен быть закрыт при открытии страницы"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка открытия попапа с ингредиентами")
def test_popup_open(browser):
    main_page = MainPage(browser)
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
    
    with allure.step("Открытие попапа"):
        constructor_page.open_ingredient_popup()
    
    with allure.step("Проверка видимости попапа"):
        assert constructor_page.is_popup_visible(), "Поп-ап не открылся после вызова метода открытия"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка закрытия попапа")
def test_popup_close(browser):
    main_page = MainPage(browser)
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
    
    with allure.step("Предварительное открытие попапа"):
        constructor_page.open_ingredient_popup()
    
    with allure.step("Закрытие попапа"):
        constructor_page.close_popup()
    
    with allure.step("Проверка невидимости попапа"):
        assert not constructor_page.is_popup_visible(), "Поп-ап остался видимым после закрытия"


@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
@allure.title("Проверка счетчика ингредиентов")
def test_ingredient_counter(browser):
    main_page = MainPage(browser)
    constructor_page = ConstructorPage(browser)
    
    with allure.step("Открытие главной страницы"):
        main_page.open()
    
    with allure.step("Проверка начального значения счетчика"):
        initial_count = constructor_page.get_ingredient_counter()
    
    with allure.step("Добавление ингредиента в бургер"):
        constructor_page.open_ingredient_popup()
        constructor_page.select_ingredient()  
        constructor_page.close_popup()
    
    with allure.step("Проверка обновления счетчика после добавления"):
        updated_count = constructor_page.get_ingredient_counter()
        assert int(updated_count) == int(initial_count) + 1, \
            f"Счетчик не обновился. Ожидалось: {int(initial_count) + 1}, получено: {updated_count}"

