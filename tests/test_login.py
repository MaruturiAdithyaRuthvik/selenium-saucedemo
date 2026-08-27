import pytest
from pages.login_page import LoginPage


def test_valid_login_navigates_to_products_page(driver):
    """Valid credentials should land the user on the Products page."""
    products_page = LoginPage(driver).open().login_as("standard_user", "secret_sauce")
    assert products_page.is_loaded(), "Expected to land on the Products page after valid login"


@pytest.mark.parametrize(
    "username, password, expected_error_substring",
    [
        ("standard_user", "wrong_password", "do not match"),
        ("nonexistent_user", "secret_sauce", "do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_invalid_login_shows_error(driver, username, password, expected_error_substring):
    """Invalid credential combinations should show an error and keep the user on the login page."""
    login_page = LoginPage(driver).open()
    login_page.attempt_login_expecting_failure(username, password)

    assert login_page.is_error_displayed(), "Expected an error message to be displayed"
    assert expected_error_substring in login_page.get_error_message(), (
        f"Error message did not contain expected text: {expected_error_substring}"
    )


def test_locked_out_user_is_blocked_with_specific_error(driver):
    """Locked-out user should be blocked with a specific error message."""
    login_page = LoginPage(driver).open()
    login_page.attempt_login_expecting_failure("locked_out_user", "secret_sauce")

    assert "locked out" in login_page.get_error_message(), "Expected locked-out error message"
