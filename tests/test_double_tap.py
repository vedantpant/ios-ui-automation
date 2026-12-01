from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_double_tap(driver):

    page = BasePage(driver)

    title = (
        AppiumBy.ACCESSIBILITY_ID,
        "playground_title"
    )

    page.double_tap(title)

    element = driver.find_element(*title)

    print(
        "Double tap target:",
        element.get_attribute("label")
    )

    assert element.is_displayed()