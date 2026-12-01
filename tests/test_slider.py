from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_slider(driver):

    page = BasePage(driver)

    slider_locator = (
        AppiumBy.ACCESSIBILITY_ID,
        "value_slider"
    )

    slider = driver.find_element(*slider_locator)

    before = int(
        slider.get_attribute("value").replace("%", "")
    )

    print("Slider before:", before)

    page.set_slider_value(
        slider_locator,
        75
    )

    slider = driver.find_element(*slider_locator)

    after = int(
        slider.get_attribute("value").replace("%", "")
    )

    print("Slider after:", after)

    assert after > before
