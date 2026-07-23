

from pages.home_page import HomePage


def test_signup_button_visible_and_redirects_to_register(driver):
    home_page = HomePage(driver).load()

    assert home_page.is_signup_button_visible(), "Sign-Up button should be visible."
    assert home_page.is_signup_button_clickable(), "Sign-Up button should be clickable."

    home_page.click_signup()

    assert home_page.wait_for_url_contains("register", timeout=15), (
        f"Expected redirect to https://www.guvi.in/register/, "
        f"but landed on: {home_page.get_current_url()}"
    )
