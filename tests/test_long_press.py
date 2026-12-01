from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_long_press(driver):

    page = BasePage(driver)

    title = (
        AppiumBy.ACCESSIBILITY_ID,
        "playground_title"
    )

    page.long_press(
        title,
        duration=2
    )

    element = driver.find_element(*title)

    print(
        "Long press target:",
        element.get_attribute("label")
    )

    assert element.is_displayed()