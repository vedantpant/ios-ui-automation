from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage

def test_banner_priority(driver):

    page = BasePage(driver)

    pod_link = (
        AppiumBy.ACCESSIBILITY_ID,
        "open_pod_simulator"
    )

    page.scroll_to_element(
        pod_link,
        direction="up",
        max_swipes=5
    )

    page.tap(pod_link)

    page.tap(
        (
            AppiumBy.ACCESSIBILITY_ID,
            "expiration_6"
        )
    )

    page.tap(
        (
            AppiumBy.ACCESSIBILITY_ID,
            "insulin_4"
        )
    )

    banner = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "pod_banner"
    )

    banner_text = banner.get_attribute("label")
    banner_state = banner.get_attribute("value")

    print("Combined banner:", banner_text)
    print("Combined state:", banner_state)

    assert banner_text == "LOW POD INSULIN"
    assert banner_state == "critical"