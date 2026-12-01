from appium import webdriver
from appium.options.ios import XCUITestOptions

def create_ios_driver():
    options = XCUITestOptions()

    options.platform_name = "iOS"
    options.automation_name = "XCUITest"
    options.device_name = "iPhone 17 Pro"
    options.platform_version = "26.0"
    options.udid = "F579C01C-55D3-4AAE-B22A-50FB5E5166F0"
    options.bundle_id = "com.vedant.AutomationPlayground"


    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    return driver