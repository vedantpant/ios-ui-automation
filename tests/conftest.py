import pytest
import os

from utils.driver_factory import create_ios_driver

@pytest.fixture
def driver():
    driver = create_ios_driver()

    yield driver

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    driver = item.funcargs.get("driver")

    if driver is None:
        return

    os.makedirs(
        "screenshots",
        exist_ok=True
    )

    safe_name = (
        item.name
        .replace("/", "_")
        .replace(" ", "_")
    )

    screenshot_path = (
        f"screenshots/{safe_name}.png"
    )

    driver.save_screenshot(
        screenshot_path
    )

    print(
        f"\nFailure screenshot: {screenshot_path}"
    )
