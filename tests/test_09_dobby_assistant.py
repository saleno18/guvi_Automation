
from pages.home_page import HomePage


def test_dobby_guvi_assistant_widget_displayed(driver):
    home_page = HomePage(driver).load()

    assert home_page.is_dobby_assistant_present(), (
        "Dobby Guvi Assistant should be displayed on the homepage."
    )
