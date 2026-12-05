---

import pytest
from pages.login_page import LoginPage


VALID_USER = "student"
VALID_PASS = "Password123"


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


def test_valid_login(login_page):
    login_page.login(VALID_USER, VALID_PASS)
    assert login_page.is_login_successful(), "Login should succeed with valid credentials"


def test_invalid_username(login_page):
    login_page.login("wronguser", VALID_PASS)
    assert login_page.is_error_displayed(), "Error should be shown for invalid username"
    assert "invalid" in login_page.get_error_message().lower()


def test_invalid_password(login_page):
    login_page.login(VALID_USER, "wrongpassword")
    assert login_page.is_error_displayed(), "Error should be shown for invalid password"
    assert "invalid" in login_page.get_error_message().lower()


def test_empty_username(login_page):
    login_page.login("", VALID_PASS)
    assert login_page.is_error_displayed(), "Error should be shown for empty username"


def test_empty_password(login_page):
    login_page.login(VALID_USER, "")
    assert login_page.is_error_displayed(), "Error should be shown for empty password"


def test_page_title(login_page):
    assert "Login" in login_page.get_page_title(), "Page title should contain Login"


def test_login_page_url(login_page):
    assert "practice-test-login" in login_page.get_current_url()

---
