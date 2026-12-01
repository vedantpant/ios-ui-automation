from appium.webdriver.common.appiumby import AppiumBy
import pytest
from pages.base_page import BasePage
from pages.pod_page import PodPage



@pytest.mark.parametrize(
        "hours, expected_text, expected_state",
        [
            (13, "NORMAL", "normal"),
            (12, "CHANGE POD SOON", "warning"),
            (6, "CHANGE POD", "critical")
        ]
)
def test_expiration_banner(
    driver,
    hours,
    expected_text,
    expected_state
    ):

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

    pod_page = PodPage(driver)

    pod_page.set_expiration(hours)

    actual_text = pod_page.get_banner_text()
    actual_state = pod_page.get_banner_state()

    print(f"{hours} h -> {actual_text} / {actual_state}")

    assert actual_state == expected_state
    assert actual_text == expected_text