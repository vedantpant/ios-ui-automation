from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_tap(driver):

    page = BasePage(driver)

    options_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "options_button"
    )

    page.scroll_to_element(
        options_button,
        direction="up",
        max_swipes=5
    )

    page.tap(options_button)

    edit_button = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "Edit"
    )

    assert edit_button.is_displayed()

    print("Tap action verified")