from pages.base_page import BasePage
from utils.driver_factory import create_ios_driver

def test_swipe_up():

    driver = create_ios_driver()

    try:
        page = BasePage(driver)

        page.swipe("up")

        print("Swipe up completed")

    finally:
        driver.quit()