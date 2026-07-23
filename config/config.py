

import os

BASE_URL = "https://www.guvi.in"
SIGNUP_URL = "https://www.guvi.in/register/"

# Explicit / implicit wait timeouts (seconds)
DEFAULT_TIMEOUT = 15
PAGE_LOAD_TIMEOUT = 20

# Browsers supported for cross-browser execution.
# Override at runtime with: pytest --browser=firefox
# NOTE: Safari is only available via SafariDriver on macOS and is not
# auto-installable via webdriver-manager; see README for enabling it.
SUPPORTED_BROWSERS = ["chrome", "firefox", "edge", "safari"]
DEFAULT_BROWSER = "chrome"
HEADLESS = True

# Expected page title, per the project's Test-Case-2 spec.
# NOTE (QA finding): as of this writing, the LIVE site's title is
# "HCL GUVI | Learn to code in your native language" (it now includes
# the "HCL" prefix following GUVI's acquisition by HCL). The spec's
# expected value below is kept literal to the requirement; the test
# reports a mismatch rather than silently normalizing it. Update this
# constant if the requirement is confirmed/updated.
EXPECTED_TITLE = "GUVI | Learn to code in your native language"

# Key navigation menu items expected on the homepage (Test-Case-8)
EXPECTED_MENU_ITEMS = ["Courses", "LIVE Classes", "Practice"]

# Login credentials (Test-Case-6, Test-Case-7, Test-Case-10)
# NOTE: Storing real credentials in source is not a security best practice.
# Prefer environment variables in a real CI/CD pipeline, e.g.:
#   os.environ.get("GUVI_USERNAME", DEFAULT_USERNAME)
VALID_USERNAME = os.environ.get("GUVI_USERNAME", "kirthisivam2504@gmail.com")
VALID_PASSWORD = os.environ.get("GUVI_PASSWORD", "KirthiAj@123")

INVALID_USERNAME = "not_a_real_user@example.com"
INVALID_PASSWORD = "WrongPassword@123"
