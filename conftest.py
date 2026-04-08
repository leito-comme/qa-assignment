import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage

BASE_URL = "file:///" + os.path.abspath("../index.html").replace("\\", "/")
VALID_USER = "admin"
VALID_PASS = "@Dm1n"


def _make_driver() -> webdriver.Chrome:
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--window-size=1280,800")
    return webdriver.Chrome(options=opts)


@pytest.fixture
def driver():
    d = _make_driver()
    d.get(BASE_URL)
    yield d
    d.quit()


@pytest.fixture
def logged_in_driver(driver):
    LoginPage(driver).login(VALID_USER, VALID_PASS)
    yield driver
