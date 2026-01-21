import pytest
from pages.login_page import LoginPage
from data.test_data import login_test_data
from utils.logger import get_logger

logger = get_logger(__name__)

@pytest.mark.parametrize("username,password,expected", login_test_data)
def test_login_scenarios(driver, username, password, expected):

    logger.info("Opening Practice Test Automation login page")
    driver.get("https://practicetestautomation.com/practice-test-login/")

    login_page = LoginPage(driver)
    logger.info(f"Trying login with username='{username}'")

    login_page.login(username, password)

    if expected == "success":
        logger.info("Valid login successful")
        assert "logged-in-successfully" in driver.current_url
        assert login_page.is_logout_visible()
    else:
        actual_error = login_page.get_error_message()
        logger.error(f"Login failed with error: {actual_error}")
        assert actual_error == expected
# def test_force_failure(driver):
#     driver.get("https://practicetestautomation.com/practice-test-login/")
#     assert False   # 🔥 Intentional failure
