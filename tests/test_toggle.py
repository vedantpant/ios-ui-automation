from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_toggle_on_and_off(driver):

    page = BasePage(driver)

    toggle = (
        AppiumBy.ACCESSIBILITY_ID,
        "notifications_toggle"
    )

    switch = driver.find_element(*toggle)

    print(
        "Initial toggle value:",
        switch.get_attribute("value")
    )

    # Turn ON
    page.set_toggle(toggle, True)

    switch = driver.find_element(*toggle)

    print(
        "Value after ON:",
        switch.get_attribute("value")
    )

    assert switch.get_attribute("value") == "1"

    # Turn OFF
    page.set_toggle(toggle, False)

    switch = driver.find_element(*toggle)

    print(
        "Value*after OFF:",
        switch.get_attribute("value")
    )

    assert switch.get_attribute("value") == "0"