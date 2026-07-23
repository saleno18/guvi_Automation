

from pages.login_page import LoginPage
from config.config import VALID_USERNAME, VALID_PASSWORD


def test_logout_after_valid_login(driver):
    login_page = LoginPage(driver).load()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    assert login_page.is_login_successful(), (
        "Precondition failed: valid-credential login should succeed before testing logout."
    )

    login_page.logout()

    assert login_page.is_on_login_page() or "sign-in" in login_page.get_current_url(), (
        "User should be logged out and returned to a logged-out state "
        "(e.g. redirected to the login page)."
    )
