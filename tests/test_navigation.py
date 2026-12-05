---

import pytest
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


BASE_URL = "https://practicetestautomation.com"


@pytest.fixture
def page(driver):
    base = BasePage(driver)
    base.navigate_to(BASE_URL)
    return base


def test_home_page_loads(page):
    assert "Practice" in page.get_page_title()


def test_navigate_to_login(page):
    page.navigate_to(f"{BASE_URL}/practice-test-login")
    assert "practice-test-login" in page.get_current_url()


def test_navigate_to_exceptions(page):
    page.navigate_to(f"{BASE_URL}/practice/exceptions")
    assert "exceptions" in page.get_current_url()


def test_navigate_back_and_forward(page):
    page.navigate_to(f"{BASE_URL}/practice-test-login")
    page.driver.back()
    assert BASE_URL in page.get_current_url()
    page.driver.forward()
    assert "practice-test-login" in page.get_current_url()


def test_page_refresh(page):
    page.navigate_to(f"{BASE_URL}/practice-test-login")
    page.driver.refresh()
    assert "practice-test-login" in page.get_current_url()


def test_login_page_has_username_field(page):
    page.navigate_to(f"{BASE_URL}/practice-test-login")
    assert page.is_element_visible(By.ID, "username")


def test_login_page_has_password_field(page):
    page.navigate_to(f"{BASE_URL}/practice-test-login")
    assert page.is_element_visible(By.ID, "password")


def test_login_page_has_submit_button(page):
    page.navigate_to(f"{BASE_URL}/practice-test-login")
    assert page.is_element_visible(By.ID, "submit")


def test_multiple_page_navigation(page):
    urls = [
        f"{BASE_URL}/practice-test-login",
        f"{BASE_URL}/practice/exceptions",
        f"{BASE_URL}/practice-test-login",
    ]
    for url in urls:
        page.navigate_to(url)
        assert BASE_URL in page.get_current_url()

---
