from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage

def test_add_item(driver):

    page = BasePage(driver)

    add_button = (
        AppiumBy.ACCESSIBILITY_ID,
        "add_item_button"
    )

    item_2 = (
        AppiumBy.ACCESSIBILITY_ID,
        "Item 2"
    )

    page.add_item(add_button)

    element = page.scroll_to_element(
            item_2,
            direction="up",
            max_swipes=3
        )

    print("Added item:",
          element.get_attribute("label")
    )
    

    assert element.is_displayed()

    delete_item_2 = (
        AppiumBy.ACCESSIBILITY_ID,
        "delete_Item 2"
    )

    page.delete_item(delete_item_2)

    remaining_items = driver.find_elements(
        AppiumBy.ACCESSIBILITY_ID,
        "Item 2"
    )

    print(
        "Item 2 count after delete:",
        len(remaining_items)
    )

    assert len(remaining_items) == 0