from appium import webdriver
from appium.options.ios import XCUITestOptions
from pathlib import Path

from utils.config_reader import (
    get_device_config,
    get_app_config
    )

def create_ios_driver(device_name: str=None, app_version: str=None):

    device = get_device_config(device_name)

    app = get_app_config(app_version)

    options = XCUITestOptions()

    options.platform_name = "iOS"
    options.automation_name = "XCUITest"

    options.device_name = device["device_name"]
    options.platform_version = device["platform_version"]
    options.udid = device["udid"]

    options.bundle_id = app["bundle_id"]

    if app["app_path"]:
        app_path = Path(app["app_path"]).expanduser().resolve()

        if not app_path.exists():
            raise FileNotFoundError(f"App path '{app_path}' does not exist.")
        
        options.app = str(app_path)

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    return driver