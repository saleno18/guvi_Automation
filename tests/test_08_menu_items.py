

import pytest
from pages.home_page import HomePage
from config.config import EXPECTED_MENU_ITEMS


@pytest.mark.parametrize("menu_item", EXPECTED_MENU_ITEMS)
def test_key_menu_item_visible_on_homepage(driver, menu_item):
    home_page = HomePage(driver).load()

    assert home_page.is_menu_item_visible(menu_item), (
        f"Menu item '{menu_item}' should be visible and accessible on the homepage."
    )
