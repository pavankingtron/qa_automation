from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils

class ForgotPasswordPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    email_input = (By.ID, "email")
    reset_button = (By.ID, "resetBtn")
    message_text = (By.ID, "msg")

    def enter_email(self, email):
        self.driver.find_element(*self.email_input).send_keys(email)

    def click_reset(self):
        self.wait.wait_for_element_clickable(self.reset_button).click()


    def reset_password(self, email):
        self.enter_email(email)
        self.click_reset()

    def get_message(self):
        return self.wait.wait_for_element_visible(self.message_text).text
