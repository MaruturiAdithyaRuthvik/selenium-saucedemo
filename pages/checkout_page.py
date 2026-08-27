from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def fill_info_and_continue(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BUTTON)
        return CheckoutOverviewPage(self.driver)

    def continue_with_missing_fields_expecting_error(self):
        self.click(self.CONTINUE_BUTTON)
        return self.get_text(self.ERROR_MESSAGE)


class CheckoutOverviewPage(BasePage):
    TOTAL_LABEL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")

    def get_total_text(self):
        return self.get_text(self.TOTAL_LABEL)

    def finish_order(self):
        self.click(self.FINISH_BUTTON)
        return CheckoutCompletePage(self.driver)


class CheckoutCompletePage(BasePage):
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def get_confirmation_text(self):
        return self.get_text(self.COMPLETE_HEADER)
