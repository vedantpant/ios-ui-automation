from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_options_menu(driver):

    page = BasePage(driver)

    options_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "options_button"
    )

    page.scroll_to_element(
        options_button,
        direction="up",
        max_swipes=3
    )

    page.open_options(options_button)

    edit_button = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "Edit"
    )

    print(
        "Options menu item:",
        edit_button.get_attribute("label")
    )

    assert edit_button.is_displayed()