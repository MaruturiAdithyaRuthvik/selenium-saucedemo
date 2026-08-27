from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.products_page import ProductsPage


class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    URL = "https://www.saucedemo.com/"

    def open(self):
        self.driver.get(self.URL)
        return self

    def login_as(self, username, password):
        """Happy path: logs in and returns the next page object."""
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return ProductsPage(self.driver)

    def attempt_login_expecting_failure(self, username, password):
        """Negative path: stays on this page so the error can be asserted."""
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        try:
            return self.wait_visible(self.ERROR_MESSAGE).is_displayed()
        except Exception:
            return False
