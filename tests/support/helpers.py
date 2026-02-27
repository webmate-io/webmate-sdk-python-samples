from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def wait_for_css(driver, selector: str, timeout: int = 20):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
    )



def run_example_form_flow(driver, browser_session_ref):
    driver.get("http://www.examplepage.org/form_interaction")

    wait_for_css(driver, "#lk").click()
    success_text = wait_for_css(driver, ".success").text
    assert success_text == "Link Clicked!"
    browser_session_ref.create_state("after link")

    browser_session_ref.start_action("Click on button")
    wait_for_css(driver, "#bn").click()
    browser_session_ref.finish_action()

    browser_session_ref.start_action("Click on checkbox")
    wait_for_css(driver, "#ck").click()
    browser_session_ref.finish_action()

    browser_session_ref.start_action("Click on radiobutton")
    wait_for_css(driver, "#rd").click()
    browser_session_ref.create_state("after radio button")
    browser_session_ref.finish_action("was successful")

    wait_for_css(driver, "#mover").click()
    wait_for_css(driver, "#text-input").send_keys("Test test")
    wait_for_css(driver, "#area").send_keys("Here some more test")
