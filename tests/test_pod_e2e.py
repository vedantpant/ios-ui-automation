from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from pages.pod_page import PodPage


def test_complete_pod_workflow(driver):

    page = BasePage(driver)

    # Navigate from Actions screen to Pod Simulator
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

    pod_page = PodPage(driver)

    # Initial state
    assert pod_page.get_banner_text() == "NORMAL"
    assert pod_page.get_banner_state() == "normal"

    # Expiration warning
    pod_page.set_expiration(12)

    assert pod_page.get_banner_text() == "CHANGE POD SOON"
    assert pod_page.get_banner_state() == "warning"

    # Expiration becomes critical
    pod_page.set_expiration(6)

    assert pod_page.get_banner_text() == "CHANGE POD"
    assert pod_page.get_banner_state() == "critical"

    # Low insulin takes priority
    pod_page.set_insulin(4)

    assert pod_page.get_banner_text() == "LOW POD INSULIN"
    assert pod_page.get_banner_state() == "critical"
    assert pod_page.get_remaining_insulin() == "4 U"

    # Change Pod / reset
    pod_page.change_pod()

    assert pod_page.get_banner_text() == "NORMAL"
    assert pod_page.get_banner_state() == "normal"
    assert pod_page.get_remaining_insulin() == "6 U"
    assert pod_page.get_expiration() == "Expires in 13 hours"

    print("Complete Pod workflow passed")