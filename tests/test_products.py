import pytest
from pages.login_page import LoginPage


@pytest.fixture
def products_page(driver):
    """Every test in this file needs a logged-in session first."""
    return LoginPage(driver).open().login_as("standard_user", "secret_sauce")


def test_add_single_product_updates_cart_badge(products_page):
    products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    assert products_page.get_cart_item_count() == 1, (
        "Cart badge should reflect one item after adding a product"
    )


def test_add_multiple_products_accumulates_cart_badge(products_page):
    products_page.add_product_to_cart_by_name("Sauce Labs Backpack")
    products_page.add_product_to_cart_by_name("Sauce Labs Bike Light")
    products_page.add_product_to_cart_by_name("Sauce Labs Bolt T-Shirt")

    assert products_page.get_cart_item_count() == 3, (
        "Cart badge should reflect three items after adding three products"
    )


def test_sort_by_price_low_to_high_orders_products_correctly(products_page):
    products_page.sort_by_price_low_to_high()
    prices = products_page.get_displayed_prices()

    assert prices == sorted(prices), "Products were not sorted correctly by ascending price"


def test_cart_item_added_on_products_page_appears_on_cart_page(products_page):
    products_page.add_product_to_cart_by_name("Sauce Labs Fleece Jacket")
    cart_page = products_page.go_to_cart()

    assert cart_page.get_item_count() == 1, "Cart page should show the one item that was added"
