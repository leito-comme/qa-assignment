from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TIMEOUT_SHORT = 3
TIMEOUT_DEFAULT = 10
TIMEOUT_LONG = 15


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT_DEFAULT)

    def wait_for_element_visible(self, locator, timeout=TIMEOUT_DEFAULT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator, timeout=TIMEOUT_DEFAULT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_text(self, locator, timeout=TIMEOUT_SHORT) -> str:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.find_element(*locator).get_attribute("textContent").strip()
                != ""
            )
        except Exception:
            pass
        return self.driver.find_element(*locator).text

    def clear_and_send_keys(self, locator, text: str) -> None:
        field = self.wait_for_element_visible(locator)
        field.clear()
        if text:
            field.send_keys(text)

    def click_element(self, locator) -> None:
        self.wait_for_element_clickable(locator).click()

    def get_element_text(self, locator) -> str:
        return self.driver.find_element(*locator).text

    def is_element_visible(self, locator) -> bool:
        try:
            el = self.driver.find_element(*locator)
            return (
                "hidden" not in (el.get_attribute("class") or "") and el.is_displayed()
            )
        except Exception:
            return False
