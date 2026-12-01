from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage

def test_numeric_input(driver):

    page = BasePage(driver)

    number_field = (
        AppiumBy.ACCESSIBILITY_ID,
        "number_input"
    )

    page.enter_number(
        number_field,
        120
    )

    field = driver.find_element(
        AppiumBy.ACCESSIBILITY_ID,
        "number_input"
    )

    print("numeric value:",
          field.get_attribute("value")
    )

    assert field.get_attribute("value") == "120"
    

