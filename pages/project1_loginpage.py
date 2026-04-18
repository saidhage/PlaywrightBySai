import page
from playwright.sync_api import Page, expect


class loginPage():

    def __init__(self, page):
        self.page = page
        self.locator_email = page.get_by_placeholder("email@example.com")
        self.locator_pass = page.get_by_placeholder("enter your passsword")
        self.locator_login_button = page.get_by_role("button", name="login")
       # self.error_message = page.locator("text = Incorrect email or password")
       # self.error_message = page.get_by_role("alert")
        self.error_message = page.locator(".toast-message")
    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client/#/auth/login")


    def loginfunctionality(self, user_data):

        self.locator_email.fill(user_data["username"])
        self.locator_pass.fill(user_data["password"])
        self.locator_login_button.click()

    def checkin(self, userr_daata):
        self.locator_email.fill(userr_daata["username"])
        self.locator_pass.fill(userr_daata["password"])
        self.locator_login_button.click()

    def loginfailure(self, userr_daata, expected_text):
        self.locator_email.fill(userr_daata["username"])
        self.locator_pass.fill(userr_daata["invalid_pass"])
        self.locator_login_button.click()
        #expect(self.error_message).to_contain_text("Incorrect username or password.")
        expect(self.error_message).to_be_visible(timeout=5000)
        expect(self.error_message).to_contain_text(expected_text)




