

from pages.home_page import HomePage
from pages.signup_page import SignupPage
from config.config import SIGNUP_URL


def test_signup_redirects_and_loads_correctly(driver):
    home_page = HomePage(driver).load()
    home_page.click_signup()

    assert home_page.wait_for_url_contains("register", timeout=15), (
        "The redirected URL should be https://www.guvi.in/register/"
    )
    assert home_page.get_current_url().rstrip("/") == SIGNUP_URL.rstrip("/"), (
        f"Expected exact URL '{SIGNUP_URL}', got '{home_page.get_current_url()}'"
    )

    signup_page = SignupPage(driver)
    assert signup_page.is_loaded_successfully(), "The Sign-Up page should load properly."
