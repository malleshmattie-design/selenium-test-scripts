---

import pytest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.login_page import LoginPage


LOGIN_URL = "https://practicetestautomation.com/practice-test-login"


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


def test_username_field_accepts_text(login_page):
    login_page.enter_username("testuser")
    value = login_page.find_element(By.ID, "username").get_attribute("value")
    assert value == "testuser"


def test_password_field_accepts_text(login_page):
    login_page.enter_password("testpass")
    value = login_page.find_element(By.ID, "password").get_attribute("value")
    assert value == "testpass"


def test_password_field_is_masked(login_page):
    field_type = login_page.find_element(By.ID, "password").get_attribute("type")
    assert field_type == "password", "Password field should be masked"


def test_username_field_is_text_type(login_page):
    field_type = login_page.find_element(By.ID, "username").get_attribute("type")
    assert field_type == "text", "Username field should be text type"


def test_submit_button_is_clickable(login_page):
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    wait = WebDriverWait(login_page.driver, 10)
    button = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
    assert button is not None


def test_error_not_shown_on_page_load(login_page):
    assert not login_page.is_error_displayed(), \
        "Error message should not be visible on page load"


def test_username_field_cleared_after_reopen(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("firstuser")
    page.open()
    value = page.find_element(By.ID, "username").get_attribute("value")
    assert value == "", "Username field should be empty after page reload"


def test_long_username_input(login_page):
    long_username = "a" * 100
    login_page.login(long_username, "Password123")
    assert login_page.is_error_displayed(), \
        "Error should be shown for excessively long username"


def test_special_characters_in_username(login_page):
    login_page.login("!@#$%^&*()", "Password123")
    assert login_page.is_error_displayed(), \
        "Error should be shown for special character username"

---
