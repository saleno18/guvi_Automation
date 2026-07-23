

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SignupPage(BasePage):

    SIGNUP_URL = "https://www.guvi.in/register/"

    # A distinguishing element confirming the register form has loaded.
    SIGNUP_FORM_INDICATOR = (
        By.XPATH,
        "//input[@type='email' or @type='text' or @type='password'] | "
        "//*[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'sign up') "
        "or contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'signup') "
        "or contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'register')]",
    )

    def is_loaded_successfully(self) -> bool:
        """Confirm the register page loaded: URL matches and the form is present."""
        url_matches = "register" in self.get_current_url()
        ready = self.driver.execute_script("return document.readyState") == "complete"
        form_present = self.is_visible(self.SIGNUP_FORM_INDICATOR, timeout=15)
        return url_matches and ready and form_present
