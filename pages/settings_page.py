from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage

class SettingsPage(BasePage):

    GENERAL = (
        AppiumBy.ACCESSIBILITY_ID,
        "General"
    )

    APPS = (
        AppiumBy.ACCESSIBILITY_ID,
        "Apps"
    )

    SEARCH_FIELD = (
        AppiumBy.CLASS_NAME,
        "XCUIElementTypeSearchField"
    )

    def open_general(self):
        self.tap(self.GENERAL)

    def search(self, text):
        self.enter_text(
            self.SEARCH_FIELD,
            text
        )

    def scroll_to_apps(self):
        return self.scroll_to_element(
            self.APPS,
            direction="up"
        )