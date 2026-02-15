from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//button[contains(text(), 'Конструктор')]")

    ORDERS_FEED_BUTTON = (By.XPATH, "//a[contains(text(), 'Лента Заказов')]")



class ConstructorPageLocators:
    INGREDIENT_ITEM = (By.XPATH, "//a[contains(., 'Флюоресцентная булка R2-D3')]")

    INGREDIENT_POPUP = (By.XPATH, "//section[contains(., 'Детали ингредиента')]")

    CLOSE_POPUP_BUTTON = (By.XPATH, "//button[.//svg[@width='24' and @height='24']]")

    INGREDIENT_COUNTER = (By.XPATH, "//div[contains(@class, 'counter_counter')]")


class OrdersFeedLocators:
    ORDERS_COUNT_ALL_TIME = (By.XPATH, "//p[contains(text(), 'Выполнено за всё время')]/following-sibling::p")

    ORDERS_COUNT_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")

    ORDERS_IN_PROGRESS = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul")

