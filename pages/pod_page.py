from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class PodPage(BasePage):

    BANNER = (
        AppiumBy.ACCESSIBILITY_ID,
        "pod_banner"
    )

    REMAINING_INSULIN = (
        AppiumBy.ACCESSIBILITY_ID,
        "remaining_insulin"
    )

    EXPIRATION_VALUE = (
        AppiumBy.ACCESSIBILITY_ID,
        "expiration_value"
    )

    CHANGE_POD_BUTTON = (
        AppiumBy.ACCESSIBILITY_ID,
        "change_pod_button"
    )

    INSULIN_PRESETS = {
        6: (
            AppiumBy.ACCESSIBILITY_ID,
            "insulin_6"
        ),
        5: (
            AppiumBy.ACCESSIBILITY_ID,
            "insulin_5"
        ),
        4: (
            AppiumBy.ACCESSIBILITY_ID,
            "insulin_4"
        ),
    }

    EXPIRATION_PRESETS = {
        13: (
            AppiumBy.ACCESSIBILITY_ID,
            "expiration_13"
        ),
        12: (
            AppiumBy.ACCESSIBILITY_ID,
            "expiration_12"
        ),
        6: (
            AppiumBy.ACCESSIBILITY_ID,
            "expiration_6"
        ),
    }

    def set_insulin(self, units):
        locator = self.INSULIN_PRESETS.get(units)

        if locator is None:
            raise ValueError(
                f"Unsupported insulin value: {units}"
            )

        self.tap(locator)

    def set_expiration(self, hours):
        locator = self.EXPIRATION_PRESETS.get(hours)

        if locator is None:
            raise ValueError(
                f"Unsupported expiration value: {hours}"
            )

        self.tap(locator)

    def get_banner_text(self):
        banner = self.wait.until(
            EC.visibility_of_element_located(
                self.BANNER
            )
        )

        return banner.get_attribute("label")

    def get_banner_state(self):
        banner = self.wait.until(
            EC.visibility_of_element_located(
                self.BANNER
            )
        )

        return banner.get_attribute("value")

    def get_remaining_insulin(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.REMAINING_INSULIN
            )
        )

        return element.get_attribute("label")

    def get_expiration(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.EXPIRATION_VALUE
            )
        )

        return element.get_attribute("label")

    def change_pod(self):
        self.tap(self.CHANGE_POD_BUTTON)