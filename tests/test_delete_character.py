from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_delete_last_character(driver):

    page = BasePage(driver)

    text_field = (
        AppiumBy.ACCESSIBILITY_ID,
        "text_input"
    )

    page.enter_text(
        text_field,
        "Vedant"
    )

    page.delete_last_character(
        text_field
    )

    field = driver.find_element(*text_field)

    actual_value = field.get_attribute("value")

    print(
        "Value after delete:",
*       actual_value
    )

    assert actual_value == "Vedan"