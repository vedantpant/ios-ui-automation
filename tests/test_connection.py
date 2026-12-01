from utils.driver_factory import create_ios_driver


def test_ios_connection():
    driver = create_ios_driver()

    print("Session ID:", driver.session_id)
    print("Device:", driver.capabilities.get("deviceName"))

    assert driver.session_id is not None

    driver.quit()