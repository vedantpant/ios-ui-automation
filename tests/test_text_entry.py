from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_enter_text(driver):

    page = BasePage(driver)

    text_field = (
        AppiumBy.ACCESSIBILITY_ID,
        "text_input"
    )

    page.enter_text(
        text_field,
        "Vedant"
    )

    field = driver.find_element(*text_field)

    actual_value = field.get_attribute("value")

    print("Text value:", actual_value)

    assert actual_value == "Vedant"