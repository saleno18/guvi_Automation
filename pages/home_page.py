

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import config


class HomePage(BasePage):

    LOGIN_BUTTON = (By.XPATH, "//a[normalize-space()='Login'] | //button[normalize-space()='Login']")
    SIGNUP_BUTTON = (By.XPATH, "//a[normalize-space()='Sign up'] | //button[normalize-space()='Sign up']")

    # Main navigation menu items
    def menu_item_locator(self, name: str):
        return (By.XPATH, f"//nav//*[self::a or self::span or self::button][normalize-space()='{name}']")

    # Dobby Guvi Assistant chat widget. GUVI's assistant is typically
    # injected as a floating widget/iframe; match on id/class containing
    # "dobby" (case-insensitive) as the most stable available signal.
    DOBBY_ASSISTANT_WIDGET = (
        By.XPATH,
        "//*[contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dobby') "
        "or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'dobby') "
        "or contains(translate(@id,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'chatbot') "
        "or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'chatbot')]",
    )

    def load(self):
        """Navigate to the GUVI homepage."""
        self.open(config.BASE_URL)
        return self

    def is_loaded_successfully(self) -> bool:
        """
        Confirm the homepage loaded without error: the document is in a
        'complete' ready state and a known header element is present.
        """
        ready = self.driver.execute_script("return document.readyState") == "complete"
        header_present = self.is_visible(self.LOGIN_BUTTON, timeout=15) or self.is_visible(
            self.SIGNUP_BUTTON, timeout=5
        )
        return ready and header_present

    def get_page_title(self) -> str:
        return self.get_title()

    def is_login_button_visible(self) -> bool:
        return self.is_visible(self.LOGIN_BUTTON, timeout=10)

    def is_login_button_clickable(self) -> bool:
        return self.is_clickable(self.LOGIN_BUTTON, timeout=10)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def is_signup_button_visible(self) -> bool:
        return self.is_visible(self.SIGNUP_BUTTON, timeout=10)

    def is_signup_button_clickable(self) -> bool:
        return self.is_clickable(self.SIGNUP_BUTTON, timeout=10)

    def click_signup(self):
        self.click(self.SIGNUP_BUTTON)

    def is_menu_item_visible(self, name: str) -> bool:
        return self.is_visible(self.menu_item_locator(name), timeout=10)

    def is_dobby_assistant_present(self) -> bool:
        """Return True if the Dobby Guvi Assistant widget is present on the page."""
        return self.is_visible(self.DOBBY_ASSISTANT_WIDGET, timeout=10)
