from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_open_pod_simulation(driver):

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

    page.navigate_to(pod_link)

    banner = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "pod_banner"
    )

    print(
        "Initial banner:",
        banner.get_attribute("label")
    )

    assert banner.is_displayed()