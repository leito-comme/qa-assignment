from selenium.webdriver.common.by import By
from .base_page import BasePage


class AppPage(BasePage):
    APP = (By.ID, "app")
    USER_INITIALS = (By.ID, "userInitials")
    LOGOUT_BTN = (By.CSS_SELECTOR, "button.logout")

    _NAV = {
        "cameras": (By.XPATH, "//nav[@class='nav']//button[text()='Cameras']"),
        "lenses": (By.XPATH, "//nav[@class='nav']//button[text()='Lenses']"),
        "contact": (By.XPATH, "//nav[@class='nav']//button[text()='Contact']"),
    }

    def wait_until_loaded(self) -> None:
        self.wait.until(
            lambda d: "hidden"
            not in (d.find_element(By.ID, "app").get_attribute("class") or "")
        )

    def is_logged_in(self) -> bool:
        return "hidden" not in (
            self.driver.find_element(*self.APP).get_attribute("class") or ""
        )

    def get_user_initials(self) -> str:
        self.wait.until(
            lambda d: d.find_element(*self.USER_INITIALS)
            .get_attribute("textContent")
            .strip()
            != ""
        )
        return (
            self.driver.find_element(*self.USER_INITIALS)
            .get_attribute("textContent")
            .strip()
        )

    def navigate_to(self, tab: str) -> None:
        self.click_element(self._NAV[tab])

    def is_page_visible(self, page_id: str) -> bool:
        el = self.driver.find_element(By.ID, page_id)
        return "hidden" not in (el.get_attribute("class") or "")

    def logout(self) -> None:
        self.click_element(self.LOGOUT_BTN)
