

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config import config


class LoginPage(BasePage):

    LOGIN_URL = "https://www.guvi.in/sign-in/"

    # The login form accepts either a registered email or username in the
    # same field; matched broadly via placeholder/type since exact
    # id/name attributes are assigned by the SPA's build and may change
    # between deploys.
    USERNAME_OR_EMAIL_INPUT = (
        By.XPATH,
        "//input[@type='text' or @type='email' or "
        "contains(translate(@placeholder,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'email') or "
        "contains(translate(@placeholder,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'username')]",
    )
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Login'] | //a[normalize-space()='Login']")
    ERROR_MESSAGE = (
        By.XPATH,
        "//*[contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'incorrect') "
        "or contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'invalid') "
        "or contains(translate(text(),'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'incorrect')]",
    )
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Forgot password ?")

    # Post-login indicators (profile menu / avatar / dashboard link)
    PROFILE_MENU = (
        By.XPATH,
        "//*[contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'profile') "
        "or contains(translate(@class,'ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz'),'avatar')]",
    )
    LOGOUT_OPTION = (By.XPATH, "//*[normalize-space()='Logout' or normalize-space()='Log out']")

    def load(self):
        """Navigate directly to the login page."""
        self.open(self.LOGIN_URL)
        return self

    def login(self, username_or_email: str, password: str):
        """Perform a login attempt with the supplied credentials."""
        self.type_text(self.USERNAME_OR_EMAIL_INPUT, username_or_email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_SUBMIT_BUTTON)

    def is_login_successful(self) -> bool:
        """
        Return True if login succeeded: the URL changes away from the
        login page and a profile/dashboard indicator becomes visible.
        """
        left_login_page = self.wait_for_url_contains(config.BASE_URL, timeout=15) and (
            "sign-in" not in self.get_current_url()
        )
        profile_visible = self.is_visible(self.PROFILE_MENU, timeout=10)
        return left_login_page or profile_visible

    def get_error_message(self) -> str:
        """Return the invalid-credentials error text, if present."""
        if self.is_visible(self.ERROR_MESSAGE, timeout=8):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def logout(self):
        """Open the profile menu and click Logout."""
        self.click(self.PROFILE_MENU)
        self.click(self.LOGOUT_OPTION)

    def is_on_login_page(self) -> bool:
        """Return True if the current page is the login page."""
        return "sign-in" in self.get_current_url() or self.is_visible(self.LOGIN_SUBMIT_BUTTON, timeout=5)
