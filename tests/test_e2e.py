import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.app_page import AppPage
from pages.contact_page import ContactPage


# Shared fixture so we can remove unneccesary repetitions
@pytest.fixture
def contact_page(logged_in_driver) -> ContactPage:
    app = AppPage(logged_in_driver)
    app.wait_until_loaded()
    app.navigate_to("contact")
    return ContactPage(logged_in_driver)


# Login
class TestLogin:

    def test_valid_login_hides_login_page(self, logged_in_driver):
        assert not LoginPage(logged_in_driver).is_visible()

    def test_valid_login_shows_app(self, logged_in_driver):
        assert AppPage(logged_in_driver).is_logged_in()

    def test_valid_login_shows_initials(self, logged_in_driver):
        assert AppPage(logged_in_driver).get_user_initials() == "AD"

    def test_invalid_credentials_show_error(self, driver):
        LoginPage(driver).login("name", "pass")
        assert LoginPage(driver).get_error() == "Invalid credentials"

    def test_empty_credentials_show_error(self, driver):
        LoginPage(driver).login("", "")
        assert LoginPage(driver).get_error() == "Invalid credentials"


# Nav
class TestNavigation:

    def test_cameras_visible_after_login(self, logged_in_driver):
        app = AppPage(logged_in_driver)
        app.wait_until_loaded()
        assert app.is_page_visible("cameras")

    def test_navigate_to_lenses(self, logged_in_driver):
        app = AppPage(logged_in_driver)
        app.wait_until_loaded()
        app.navigate_to("lenses")
        assert app.is_page_visible("lenses")
        assert not app.is_page_visible("cameras")

    def test_navigate_to_contact(self, logged_in_driver):
        app = AppPage(logged_in_driver)
        app.wait_until_loaded()
        app.navigate_to("contact")
        assert app.is_page_visible("contact")
        assert not app.is_page_visible("cameras")

    def test_navigate_back_to_cameras(self, logged_in_driver):
        app = AppPage(logged_in_driver)
        app.wait_until_loaded()
        app.navigate_to("lenses")
        app.navigate_to("cameras")
        assert app.is_page_visible("cameras")
        assert not app.is_page_visible("lenses")


# Logout
class TestLogout:

    def test_logout_shows_login_page(self, logged_in_driver):
        AppPage(logged_in_driver).wait_until_loaded()
        AppPage(logged_in_driver).logout()
        login_el = WebDriverWait(logged_in_driver, 10).until(
            EC.presence_of_element_located((By.ID, "loginPage"))
        )
        assert login_el.is_displayed()

    def test_logout_hides_app(self, logged_in_driver):
        AppPage(logged_in_driver).wait_until_loaded()
        AppPage(logged_in_driver).logout()
        WebDriverWait(logged_in_driver, 10).until(
            lambda d: "hidden"
            in (d.find_element(By.ID, "app").get_attribute("class") or "")
        )
        classes = logged_in_driver.find_element(By.ID, "app").get_attribute("class")
        assert "hidden" in classes


# Contact form
class TestContactFormValidation:

    def test_empty_name_shows_error(self, contact_page):
        contact_page.fill_contact_form(email="test@mail.com", phone="+1234567890")
        contact_page.submit()
        assert contact_page.get_name_error() == "Name is required"

    def test_empty_email_shows_error(self, contact_page):
        contact_page.fill_contact_form(name="John", phone="+1234567890")
        contact_page.submit()
        assert contact_page.get_email_error() == "Email is required"

    def test_empty_phone_shows_error(self, contact_page):
        contact_page.fill_contact_form(name="John", email="john@mail.com")
        contact_page.submit()
        assert contact_page.get_phone_error() == "Phone is required"

    def test_invalid_email_format(self, contact_page):
        contact_page.fill_contact_form(
            name="John", email="not-an-email", phone="+1234567890"
        )
        contact_page.submit()
        assert "example@mail.com" in contact_page.get_email_error()

    def test_invalid_phone_too_short(self, contact_page):
        contact_page.fill_contact_form(name="test", email="test@gmail.com", phone="123")
        contact_page.submit()
        assert "7-15 digits" in contact_page.get_phone_error()

    def test_valid_form_shows_success(self, contact_page):
        contact_page.fill_contact_form(
            name="Test User",
            email="test@gmail.com",
            phone="+359888123456",
            message="Hello there",
        )
        contact_page.submit()
        assert contact_page.get_success() == "Message sent successfully!"


# Security
class TestSecurity:

    def test_sql_injection_is_rejected(self, driver):
        LoginPage(driver).login("' OR '1'='1", "anything")
        assert not AppPage(
            driver
        ).is_logged_in(), "SQL injection payload granted access — SECURITY ISSUE"

    def test_password_field_is_masked(self, driver):
        LoginPage(driver).open()
        pwd_field = driver.find_element(*LoginPage.PASSWORD)
        assert (
            pwd_field.get_attribute("type") == "password"
        ), "Password field is not masked (type != 'password')"


# Responsiveness
class TestResponsiveness:

    def test_login_visible_on_mobile(self, driver):
        driver.set_window_size(375, 812)
        driver.refresh()
        field = driver.find_element(*LoginPage.USERNAME)
        assert field.is_displayed(), "Username field not visible on mobile (375x812)"

    def test_app_visible_on_desktop(self, logged_in_driver):
        logged_in_driver.set_window_size(1280, 800)
        app = AppPage(logged_in_driver)
        app.wait_until_loaded()
        assert app.is_logged_in(), "App not visible on desktop (1280x800)"
