from selenium.webdriver.common.by import By
from .base_page import BasePage


class ContactPage(BasePage):
    NAME_INPUT = (By.ID, "name")
    EMAIL_INPUT = (By.ID, "email")
    PHONE_INPUT = (By.ID, "phone")
    MSG_INPUT = (By.ID, "message")
    SUBMIT_BTN = (By.XPATH, "//section[@id='contact']//button[@type='submit']")
    NAME_ERR = (By.ID, "nameError")
    EMAIL_ERR = (By.ID, "emailError")
    PHONE_ERR = (By.ID, "phoneError")
    FORM_OK = (By.ID, "formSuccess")

    def fill_contact_form(self, name="", email="", phone="", message="") -> None:
        self.clear_and_send_keys(self.NAME_INPUT, name)
        self.clear_and_send_keys(self.EMAIL_INPUT, email)
        self.clear_and_send_keys(self.PHONE_INPUT, phone)
        self.clear_and_send_keys(self.MSG_INPUT, message)

    fill_form = fill_contact_form

    def submit(self) -> None:
        self.click_element(self.SUBMIT_BTN)

    def get_name_error(self) -> str:
        return self.wait_for_text(self.NAME_ERR)

    def get_email_error(self) -> str:
        return self.wait_for_text(self.EMAIL_ERR)

    def get_phone_error(self) -> str:
        return self.wait_for_text(self.PHONE_ERR)

    def get_success(self) -> str:
        return self.wait_for_text(self.FORM_OK)
