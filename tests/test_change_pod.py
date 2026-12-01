from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage


def test_change_pod_resets_state(driver):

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

    # --------------------------------
    # Set insulin to 4 U
    # --------------------------------

    insulin_4 = (
        AppiumBy.ACCESSIBILITY_ID,
        "insulin_4"
    )

    page.tap(insulin_4)

    # --------------------------------
    # Verify LOW POD INSULIN state
    # --------------------------------

    banner = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "pod_banner"
    )

    banner_text_before = banner.get_attribute("label")
    banner_state_before = banner.get_attribute("value")

    print(
        "Before CHANGE POD:",
        banner_text_before
    )

    print(
        "Banner state before reset:",
        banner_state_before
    )

    assert banner_text_before == "LOW POD INSULIN"
    assert banner_state_before == "critical"

    # --------------------------------
    # Tap CHANGE POD
    # --------------------------------

    change_pod_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "change_pod_button"
    )

    page.tap(change_pod_button)

    # --------------------------------
    # Re-find elements after reset
    # --------------------------------

    banner = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "pod_banner"
    )

    insulin = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "remaining_insulin"
    )

    expiration = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "expiration_value"
    )

    # --------------------------------
    # Read reset values
    # --------------------------------

    banner_text_after = banner.get_attribute("label")
    banner_state_after = banner.get_attribute("value")

    insulin_after = insulin.get_attribute("label")

    expiration_after = expiration.get_attribute("label")

    print(
        "After CHANGE POD:",
        banner_text_after
    )

    print(
        "Banner state after reset:",
        banner_state_after
    )

    print(
        "Insulin after reset:",
        insulin_after
    )

    print(
        "Expiration after reset:",
        expiration_after
    )

    # --------------------------------
    # Verify reset state
    # --------------------------------

    assert banner_text_after == "NORMAL"
    assert banner_state_after == "normal"

    assert insulin_after == "6 U"

    assert expiration_after == "Expires in 13 hours"