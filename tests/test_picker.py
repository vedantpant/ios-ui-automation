from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage

def test_picker_value(driver):

    page = BasePage(driver)

    picker = (
        AppiumBy.CLASS_NAME,
        "XCUIElementTypePickerWheel"
    )

    wheel = driver.find_element(*picker)

    print(
        "Picker before:",
        wheel.get_attribute("value")
    )

    page.select_picker_value(
        picker,
        70
    )

    wheel = driver.find_element(*picker)

    print(
        "Picker after:",
        wheel.get_attribute("value")
    )

    assert wheel.get_attribute("value") == "70"