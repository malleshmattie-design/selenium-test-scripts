---

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    # Locators
    USERNAME_FIELD = (By.ID, "username")
    PASSWORD_FIELD = (By.ID, "password")
    SUBMIT_BUTTON  = (By.ID, "submit")
    ERROR_MESSAGE  = (By.ID, "error")
    SUCCESS_TITLE  = (By.CLASS_NAME, "post-title")

    URL = "https://practicetestautomation.com/practice-test-login"

    def open(self):
        self.navigate_to(self.URL)

    def enter_username(self, username):
        self.enter_text(*self.USERNAME_FIELD, username)

    def enter_password(self, password):
        self.enter_text(*self.PASSWORD_FIELD, password)

    def click_submit(self):
        self.click(*self.SUBMIT_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    def get_error_message(self):
        return self.get_text(*self.ERROR_MESSAGE)

    def is_login_successful(self):
        return self.is_element_visible(*self.SUCCESS_TITLE)

    def is_error_displayed(self):
        return self.is_element_visible(*self.ERROR_MESSAGE)

---
