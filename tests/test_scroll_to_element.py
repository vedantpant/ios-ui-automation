from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_scroll_to_element(driver):

    page = BasePage(driver)

    target = (
        AppiumBy.ACCESSIBILITY_ID,
        "bottom_of_page"
    )

    element = page.scroll_to_element(
        target,
        direction="up",
        max_swipes=5
    )

    print(
        "Found element:",
        element.get_attribute("label")
    )

    assert element.is_displayed()