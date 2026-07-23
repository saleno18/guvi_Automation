

from pages.login_page import LoginPage
from config.config import VALID_USERNAME, VALID_PASSWORD


def test_login_with_valid_credentials_redirects_to_dashboard(driver):
    login_page = LoginPage(driver).load()
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    assert login_page.is_login_successful(), (
        "User should be logged in and redirected to their profile/dashboard "
        "after entering valid credentials."
    )
