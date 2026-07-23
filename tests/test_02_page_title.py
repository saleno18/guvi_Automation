

from pages.home_page import HomePage
from config.config import EXPECTED_TITLE


def test_homepage_title_matches_expected(driver):
    home_page = HomePage(driver).load()

    actual_title = home_page.get_page_title()
    assert actual_title == EXPECTED_TITLE, (
        f"Title mismatch: expected '{EXPECTED_TITLE}', but got '{actual_title}'. "
        f"(See module docstring: the live site may now include an 'HCL' prefix.)"
    )
