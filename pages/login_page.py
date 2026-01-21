from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    # Locators (REAL WEBSITE)
    username_input = (By.ID, "username")
    password_input = (By.ID, "password")
    submit_button = (By.ID, "submit")
    error_message = (By.ID, "error")
    success_message = (By.TAG_NAME, "strong")
    logout_button = (By.LINK_TEXT, "Log out")

    def enter_username(self, username):
        if username:
            self.driver.find_element(*self.username_input).send_keys(username)

    def enter_password(self, password):
        if password:
            self.driver.find_element(*self.password_input).send_keys(password)

    def click_submit(self):
        self.wait.wait_for_element_clickable(self.submit_button).click()

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    def get_error_message(self):
        return self.wait.wait_for_element_visible(self.error_message).text

    def get_success_message(self):
        return self.wait.wait_for_element_visible(self.success_message).text

    def is_logout_visible(self):
        return self.wait.wait_for_element_visible(self.logout_button).is_displayed()
