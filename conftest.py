import pytest, os, allure, re
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    options = Options ()
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        driver = item.funcargs.get("driver")
        if driver:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"{item.name}_{report.outcome}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"[ERROR] Screenshot capture failed: {e}")