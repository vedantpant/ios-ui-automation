from appium.webdriver.common.appiumby import AppiumBy

from utils.driver_factory import create_ios_driver

def test_find_switches():

    driver = create_ios_driver()

    try:
        switches = driver.find_elements(
            AppiumBy.CLASS_NAME,
            "XCUIElementTypeSwitch"
        )

        print("switch count:", len(switches))

        for switch in switches:
            print(
                "NAME:",
                switch.get_attribute("name"),
                "|VALUE:",
                switch.get_attribute("value")
            )

    finally:
        driver.quit()