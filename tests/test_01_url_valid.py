

from pages.home_page import HomePage


def test_home_url_is_valid_and_loads(driver):
    home_page = HomePage(driver).load()

    assert home_page.is_loaded_successfully(), (
        "The web application should load successfully without any error."
    )
    assert "guvi.in" in home_page.get_current_url(), (
        f"Unexpected URL after navigation: {home_page.get_current_url()}"
    )
