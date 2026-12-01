from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from utils.color_utils import (
    get_center_rgb,
    is_green,
    is_yellow,
    is_red,
)


def test_banner_colors(driver):

    page = BasePage(driver)

    # --------------------------------
    # Navigate to Pod Simulator
    # --------------------------------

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

    banner_locator = (
        AppiumBy.ACCESSIBILITY_ID,
        "pod_banner"
    )

    # --------------------------------
    # NORMAL -> GREEN
    # --------------------------------

    page.tap(
        (
            AppiumBy.ACCESSIBILITY_ID,
            "expiration_13"
        )
    )

    page.tap(
        (
            AppiumBy.ACCESSIBILITY_ID,
            "insulin_6"
        )
    )

    banner = driver.find_element(*banner_locator)

    normal_rgb = get_center_rgb(banner)

    print("Normal RGB:", normal_rgb)

    assert banner.get_attribute("value") == "normal"
    assert is_green(normal_rgb)

    # --------------------------------
    # WARNING -> YELLOW
    # --------------------------------

    page.tap(
        (
            AppiumBy.ACCESSIBILITY_ID,
            "expiration_12"
        )
    )

    banner = driver.find_element(*banner_locator)

    warning_rgb = get_center_rgb(banner)

    print("Warning RGB:", warning_rgb)

    assert banner.get_attribute("value") == "warning"
    assert is_yellow(warning_rgb)

    # --------------------------------
    # CRITICAL -> RED
    # --------------------------------

    page.tap(
        (
            AppiumBy.ACCESSIBILITY_ID,
            "insulin_4"
        )
    )

    banner = driver.find_element(*banner_locator)

    critical_rgb = get_center_rgb(banner)

    print("Critical RGB:", critical_rgb)

    assert banner.get_attribute("value") == "critical"
    assert is_red(critical_rgb)