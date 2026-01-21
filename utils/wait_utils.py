from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class WaitUtils:
    def __init__(self, driver, timeout=10, poll_frequency=0.5):
        self.wait = WebDriverWait(
            driver,
            timeout=timeout,
            poll_frequency=poll_frequency
        )

    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_url_contains(self, text):
        return self.wait.until(EC.url_contains(text))
