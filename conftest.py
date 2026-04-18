import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def presetup():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, args=["--start-maximized"], slow_mo=2000)
        context = browser.new_context(no_viewport=True)
        page = context.new_page()
        page.goto("https://rahulshettyacademy.com/client/#/auth/login")

        yield page
        page.close()
        context.close()
        browser.close()

@pytest.fixture(scope="session")
def userr_daata():
    return{
        "username": "qa.fresher@yahoo.com",
        "password": "Rahul@123",
        "invalid_pass": "3456ygh"
    }