import pytest

from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage
from pages.pod_page import PodPage


@pytest.mark.parametrize(
    "units, expected_text, expected_state",
    [
        (6, "NORMAL", "normal"),
        (5, "NORMAL", "normal"),
        (4, "LOW POD INSULIN", "critical"),
    ]
)
def test_low_insulin_boundary(
    driver,
    units,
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

    pod_page.set_insulin(units)

    actual_text = pod_page.get_banner_text()
    actual_state = pod_page.get_banner_state()

    print(
        f"{units} U -> {actual_text} / {actual_state}"
    )

    assert actual_text == expected_text
    assert actual_state == expected_state