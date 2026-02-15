import logging

def log_test_start(test_name):
    logging.info(f"🎯 Начало теста: {test_name}")

def log_test_end(test_name):
    logging.info(f"✅ Завершение теста: {test_name}")

def validate_counter_increase(initial, new):
    assert new == initial + 1, "Счётчик не увеличился"

def validate_popup(page, is_open):
    if is_open:
        assert page.is_popup_visible(), "Всплывающее окно не открылось"
    else:
        assert not page.is_popup_visible(), "Всплывающее окно не закрылось"
