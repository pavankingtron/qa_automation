import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    # Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    # Setup Chrome driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # Yield driver to test
    yield driver

    # Teardown (runs after test)
    driver.quit()

def pytest_configure(config):
    if hasattr(config, "_metadata"):
        config._metadata["Project Name"] = "QA Automation - Authentication Module"
        config._metadata["Tester"] = "Pavan Kumar"
        config._metadata["Framework"] = "Selenium + Pytest"

import os
import pytest
from datetime import datetime

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            if not os.path.exists("screenshots"):
                os.mkdir("screenshots")

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"screenshots/{item.name}_{timestamp}.png"
            driver.save_screenshot(screenshot_path)
