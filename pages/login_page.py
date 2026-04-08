from selenium.webdriver.common.by import By
from .base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, ".login-card button")
    LOGIN_ERR = (By.ID, "loginError")
    LOGIN_PAGE = (By.ID, "loginPage")

    def open(self) -> None:
        self.wait_for_element_visible(self.USERNAME)

    def login(self, username: str, password: str) -> None:
        self.open()
        self.clear_and_send_keys(self.USERNAME, username)
        self.clear_and_send_keys(self.PASSWORD, password)
        self.click_element(self.LOGIN_BTN)

    def get_error(self) -> str:
        return self.get_element_text(self.LOGIN_ERR)

    def is_visible(self) -> bool:
        el = self.driver.find_element(*self.LOGIN_PAGE)
        return "none" not in (el.get_attribute("style") or "")
