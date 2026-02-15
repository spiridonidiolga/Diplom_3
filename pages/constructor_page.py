from pages.base_page import BasePage
from locators import ConstructorPageLocators
import logging

class ConstructorPage(BasePage):
    def click_ingredient(self, index):
        ingredients = self.find_element(ConstructorPageLocators.INGREDIENT_ITEM)
        ingredients[index].click()
        logging.info(f"Нажат ингредиент {index}")

    def close_popup(self):
        self.click(ConstructorPageLocators.CLOSE_POPUP_BUTTON)
        logging.info("Закрыто всплывающее окно")

    def is_popup_visible(self):
        return self.is_element_visible(ConstructorPageLocators.INGREDIENT_POPUP)

    def get_ingredient_counter(self):
        return self.get_text(ConstructorPageLocators.INGREDIENT_COUNTER)
