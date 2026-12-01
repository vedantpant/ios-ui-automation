from appium.webdriver.common.appiumby import AppiumBy

from pages.base_page import BasePage

def test_drag_slider(driver):

    page = BasePage(driver)

    slider_locator = (
        AppiumBy.ACCESSIBILITY_ID,
        "value_slider"
    )

    slider = driver.find_element(*slider_locator)

    before = int(
        slider.get_attribute("value").replace("%","")
    )

    rect = slider.rect

    print("Slider before drag:", before)
    print("Slider rect:", rect)
    
    start_x = rect["x"] + rect["width"] // 2
    start_y = rect["y"] + rect["height"] // 2
    
    end_x = rect["x"] + int(rect["width"] * 0.85)
    end_y = start_y
    
    page.drag(
    start_x,
    start_y,
    end_x,
    end_y,
    duration=1.0
    )
    
    slider = driver.find_element(*slider_locator)
    
    after = int(
    slider.get_attribute("value").replace("%", "")
    )
    
    print("Slider after drag:", after)
    
    assert after > before
