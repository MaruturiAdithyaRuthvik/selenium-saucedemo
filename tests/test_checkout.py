import pytest
from pages.login_page import LoginPage


@pytest.fixture
def products_page_with_item(driver):
    """Every test in this file needs a logged-in session with one item already in the cart."""
    page = LoginPage(driver).open().login_as("standard_user", "secret_sauce")
    page.add_product_to_cart_by_name("Sauce Labs Backpack")
    return page


def test_complete_checkout_end_to_end_shows_confirmation(products_page_with_item):
    """Full checkout flow: cart -> info -> overview -> confirmation."""
    cart_page = products_page_with_item.go_to_cart()
    assert cart_page.get_item_count() == 1, "Expected one item carried into the cart"

    info_page = cart_page.proceed_to_checkout()
    overview_page = info_page.fill_info_and_continue("Adithya", "Maruturi", "500001")

    assert "Total" in overview_page.get_total_text(), (
        "Expected an order total to be displayed on the overview page"
    )

    complete_page = overview_page.finish_order()
    assert complete_page.get_confirmation_text() == "Thank you for your order!", (
        "Expected order confirmation message after finishing checkout"
    )


def test_checkout_with_missing_fields_shows_validation_error(products_page_with_item):
    """Checkout should block progress and show a validation error when required fields are missing."""
    info_page = products_page_with_item.go_to_cart().proceed_to_checkout()
    error = info_page.continue_with_missing_fields_expecting_error()

    assert "First Name is required" in error, "Expected a first-name-required validation error"
