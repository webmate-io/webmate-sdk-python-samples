from .helpers import wait_for_css


class ExamplePageFormInteraction:
    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get("http://www.examplepage.org/form_interaction")

    def click_link(self):
        wait_for_css(self.driver, "#lk").click()

    def click_button(self):
        wait_for_css(self.driver, "#bn").click()

    def click_checkbox(self):
        wait_for_css(self.driver, "#ck").click()

    def click_radio_button(self):
        wait_for_css(self.driver, "#rd").click()

    def fill_text_fields(self):
        wait_for_css(self.driver, "#text-input").send_keys("Test test")
        wait_for_css(self.driver, "#area").send_keys("Here some more test")
