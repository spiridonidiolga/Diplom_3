import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import BASE_URL

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_orders_counters(browser):
    browser.get(BASE_URL + "/orders")
    
    
    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".orders-feed"))
    )
    
    
    try:
        
        all_counters = WebDriverWait(browser, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".order-counter"))
        )
        
        for counter in all_counters:
            assert counter.text != ""
            
        
        total_orders = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".total-orders-count"))
        )
        assert int(total_orders.text) >= 0
        
        today_orders = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".today-orders-count"))
        )
        assert int(today_orders.text) >= 0
        
    except Exception as e:
        pytest.fail(f"Ошибка при проверке счетчиков: {str(e)}")

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_order_in_progress(browser):
    browser.get(BASE_URL + "/orders")
    
    
    in_progress_section = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".orders-in-progress"))
    )
    
    
    orders = in_progress_section.find_elements(By.CSS_SELECTOR, ".order-item")
    
    for order in orders:
        status = order.find_element(By.CSS_SELECTOR, ".order-status")
        assert status.text == "В работе"

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_orders_feed_elements(browser):
    browser.get(BASE_URL + "/orders")
    
    
    try:
        
        WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".orders-feed-header"))
        )
        
        WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".orders-list"))
        )
        
        WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".filter-panel"))
        )
        
        
        first_order = WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".order-item:first-child"))
        )
        
        assert first_order.find_element(By.CSS_SELECTOR, ".order-number").text != ""
        assert first_order.find_element(By.CSS_SELECTOR, ".order-status").text != ""
        assert first_order.find_element(By.CSS_SELECTOR, ".order-time").text != ""
        
    except Exception as e:
        pytest.fail(f"Ошибка при проверке элементов: {str(e)}")

@pytest.mark.parametrize("browser", ["chrome", "firefox"], indirect=True)
def test_orders_sorting(browser):
    browser.get(BASE_URL + "/orders")
    
    
    sort_select = WebDriverWait(browser, 10)