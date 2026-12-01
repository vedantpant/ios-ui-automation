from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_keyboard_done(driver):

    page = BasePage(driver)

    text_field = (
        AppiumBy.ACCESSIBILITY_ID,
        "text_input"
    )

    page.enter_text(
        text_field,
        "Vedant"
    )

    keyboards_before = driver.find_elements(
        AppiumBy.CLASS_NAME,
        "XCUIElementTypeKeyboard"
    )

    print(
        "Keyboards before Done:",
        len(keyboards_before)
    )

    assert len(keyboards_before) == 1

    page.tap_keyboard_action("Done")

    keyboards_after = driver.find_elements(
        AppiumBy.CLASS_NAME,
        "XCUIElementTypeKeyboard"
    )

    print(
        "Keyboards after Done:",
        len(keyboards_after)
    )

    assert len(keyboards_after) == 0