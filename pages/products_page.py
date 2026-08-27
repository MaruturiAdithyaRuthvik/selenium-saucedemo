from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")

    def is_loaded(self):
        return self.get_text(self.PAGE_TITLE).lower() == "products"

    def add_product_to_cart_by_name(self, product_name):
        test_id = product_name.lower().replace(" ", "-")
        add_button = (By.ID, f"add-to-cart-{test_id}")
        self.click(add_button)

    def get_cart_item_count(self):
        try:
            return int(self.get_text(self.CART_BADGE))
        except Exception:
            return 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
        return CartPage(self.driver)

    def sort_by_price_low_to_high(self):
        dropdown = self.wait_clickable(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value("lohi")

    def get_displayed_prices(self):
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [float(el.text.replace("$", "")) for el in elements]

    def get_displayed_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [el.text for el in elements]
