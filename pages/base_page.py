from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def tap(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    def double_tap(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        ActionChains(self.driver).double_click(element).perform()

    def long_press(self, locator, duration=2):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        self.driver.execute_script(
            "mobile: touchAndHold",
            {
                "elementId": element.id,
                "duration": duration
            }
        )

    def enter_text(self, locator, text):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()
        element.send_keys(text)

    def clear_text(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.clear()

    def delete_last_character(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.send_keys("\b")

    def tap_keyboard_action(self, action_name):
        button = self.wait.until(
            EC.element_to_be_clickable(
            ("accessibility id", action_name)
            )
        )

        button.click()

    def enter_number(self, locator, number):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()
        element.send_keys(str(number))

    def swipe(self, direction):
        self.driver.execute_script(
            "mobile:swipe",
            {
                "direction": direction
            }
        )


    def scroll_to_element(self, locator, direction="down", max_swipes=5):
        for _ in range(max_swipes):

            elements = self.driver.find_elements(*locator)

            if elements and elements[0].is_displayed():
                return elements[0]

            self.swipe(direction=direction)

        raise AssertionError(
            f"Element {locator} not visible after {max_swipes} swipes"
        )


    def select_picker_value(self, locator, value):
        picker = self.wait.until(
            EC.presence_of_element_located(
                locator
            )
        )

        picker.send_keys(str(value))


    def set_toggle(self, locator, enabled):
        toggle = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        current_value = toggle.get_attribute("value")

        is_enabled = current_value == "1"

        if is_enabled != enabled:
            toggle.click()


    def set_slider_value(self, locator, percentage):
        slider = self.wait.until(
            EC.presence_of_element_located(locator)
        )
        
        normalized_value = float(percentage) / 100
        
        if not 0 <= normalized_value <= 1:
            raise ValueError(
                "Slider percentage must be between 0 and 100"
            )

        slider.send_keys(str(normalized_value))

    def drag(self, start_x, start_y, end_x, end_y, duration=1.0):
        self.driver.execute_script(
            "mobile: dragFromToForDuration",
            {
                "duration": duration,
                "fromX": start_x,
                "fromY": start_y,
                "toX": end_x,
                "toY": end_y
            }
        )

    def drag_element_to(self, locator, end_x, end_y, duration=1.0):
        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )

        rect = element.rect

        start_x = rect["x"] + rect["width"] // 2
        start_y = rect["y"] + rect["height"] // 2

        self.drag(
            start_x,
            start_y,
            end_x,
            end_y,
            duration
        )

    def add_item(self, add_button_locator):
        self.tap(add_button_locator)


    def delete_item(self, delete_button_locator):
        self.tap(delete_button_locator)

    def open_options(self, options_locator):
        self.tap(options_locator)

    def navigate_to(self, locator):
        self.tap(locator)

    def open_pod(self):
        self.navigate_to(self.POD_BUTTON)