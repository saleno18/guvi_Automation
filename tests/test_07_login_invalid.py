

import pytest
from pages.login_page import LoginPage
from config.config import (
    VALID_USERNAME,
    INVALID_USERNAME,
    INVALID_PASSWORD,
)

INVALID_COMBINATIONS = [
    ("wrong_email_correct_password", INVALID_USERNAME, "SomePassword@123"),
    ("correct_email_wrong_password", VALID_USERNAME, INVALID_PASSWORD),
    ("both_wrong", INVALID_USERNAME, INVALID_PASSWORD),
]


@pytest.mark.parametrize(
    "username,password", [(c[1], c[2]) for c in INVALID_COMBINATIONS],
    ids=[c[0] for c in INVALID_COMBINATIONS],
)
def test_login_with_invalid_credentials_is_rejected(driver, username, password):
    login_page = LoginPage(driver).load()
    login_page.login(username, password)

    assert not login_page.is_login_successful(), "Login should fail for invalid credentials."

    error = login_page.get_error_message()
    assert error, "An appropriate error message should be displayed for invalid credentials."
