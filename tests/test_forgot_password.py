import pytest
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from data.test_data import forgot_password_data
from utils.logger import get_logger
logger = get_logger(__name__)


@pytest.mark.parametrize("email,expected", forgot_password_data)
def test_forgot_password(driver, email, expected):
    logger.info("Opening login page")
    driver.get("file:///C:/HCL python/Projects/QA_Automation/mock_app/login.html")

    logger.info("Navigating to Forgot Password page")
    driver.find_element("id", "forgotPwdLink").click()

    forgot_page = ForgotPasswordPage(driver)
    logger.info(f"Submitting forgot password for email='{email}'")

    forgot_page.reset_password(email)

    actual_msg = forgot_page.get_message()
    logger.info(f"Received message: {actual_msg}")

    assert actual_msg == expected
