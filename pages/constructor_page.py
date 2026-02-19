from pages.base_page import BasePage
from locators import ConstructorPageLocators
import logging
from selenium.webdriver.support import expected_conditions as EC
import allure

class ConstructorPage(BasePage):
    
    @allure.step("Открытие всплывающего окна ингредиента")
    def open_ingredient_popup(self):
        ingredient_button = self.wait_for_clickable(ConstructorPageLocators.INGREDIENT_ITEM)
        ingredient_button.click()
        logging.info("Открыто всплывающее окно ингредиента")
        
    @allure.step("Проверка видимости всплывающего окна")
    def is_popup_visible(self):
        try:
            return self.wait_for_element(ConstructorPageLocators.INGREDIENT_POPUP).is_displayed()
        except:
            return False
        
    @allure.step("Закрытие всплывающего окна")
    def close_popup(self):
        close_button = self.wait_for_clickable(ConstructorPageLocators.CLOSE_POPUP_BUTTON)
        close_button.click()
        logging.info("Закрыто всплывающее окно")
        
    @allure.step("Получение значения счетчика ингредиента")
    def get_ingredient_counter(self):
        return self.get_element_text(ConstructorPageLocators.INGREDIENT_COUNTER)
        
    @allure.step("Нажатие на ингредиент по индексу")
    def click_ingredient(self, index):
        ingredients = self.find_elements(ConstructorPageLocators.INGREDIENT_ITEM)
        if len(ingredients) > index:
            ingredients[index].click()
            logging.info(f"Нажать ингредиент {index}")
        else:
            logging.error(f"Недостаточно ингредиентов для индекса {index}")
            raise IndexError("Индекс ингредиента выходит за пределы списка")
            
    @allure.step("Поиск элементов по локатору")
    def find_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))
