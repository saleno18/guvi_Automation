

from pages.home_page import HomePage
from pages.login_page import LoginPage


def test_login_button_visible_and_navigates_to_login_page(driver):
    home_page = HomePage(driver).load()

    assert home_page.is_login_button_visible(), "Login button should be visible."
    assert home_page.is_login_button_clickable(), "Login button should be clickable."

    home_page.click_login()

    login_page = LoginPage(driver)
    assert login_page.is_on_login_page(), "Clicking Login should navigate to the login page."
