import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import BASE_URL

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_navigate_to_constructor(browser):
    browser.get(BASE_URL)
        
    WebDriverWait(browser, 10).until(
        EC.title_is("Ожидаемое название страницы")
    )
    
    assert browser.current_url == BASE_URL
    assert browser.title == "Ожидаемое название"
    
    
    constructor_button = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".constructor-button"))
    )
    assert constructor_button.is_displayed()

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_navigate_to_orders_feed(browser):
    browser.get(BASE_URL + "/orders")
    
    
    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".orders-feed"))
    )
    
    orders_feed = browser.find_element(By.CSS_SELECTOR, ".orders-feed")
    assert orders_feed.is_displayed()
    
    
    orders_count = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".orders-count"))
    )
    assert orders_count.text != ""

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_ingredient_popup(browser):
    browser.get(BASE_URL)
    
    
    ingredient_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".ingredient-button"))
    )
    ingredient_button.click()
    
    
    popup = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".ingredient-popup"))
    )
    assert popup.is_displayed()
    
    
    ingredient_list = browser.find_elements(By.CSS_SELECTOR, ".ingredient-item")
    assert len(ingredient_list) > 0

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_ingredient_counter(browser):
    browser.get(BASE_URL)
    
    
    counter = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".ingredient-counter"))
    )
    
    initial_count = counter.text
    
    
    add_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".add-ingredient"))
    )
    add_button.click()
    
    
    updated_counter = WebDriverWait(browser, 10).until(
        EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, ".ingredient-counter"), 
            str(int(initial_count) + 1)
        )
    )
    
    assert int(updated_counter.text) == int(initial_count) + 1




