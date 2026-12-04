import pytest
import os

from utils.driver_factory import create_ios_driver


def pytest_addoption(parser):
    parser.addoption(
        "--device",
        action="store",
        default=None,
        help="Device key from config/devices.json"
    )

    parser.addoption(
        "--app-version",
        action="store",
        default=None,
        help="App version from config/apps.json"
    )

@pytest.fixture
def driver(request):
    
    device_name = request.config.getoption("--device")
    app_version = request.config.getoption("--app-version")

    driver = create_ios_driver(
        device_name=device_name,
        app_version=app_version
    )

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
