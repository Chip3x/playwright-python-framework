from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = ""

    def __init__(self, page):
        super().__init__(page)

        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')

    def fill_username(self, username: str):
        self.fill(target=self.username_input, value=username)
        return self

    def fill_password(self, password: str):
        self.fill(target=self.password_input, value=password)
        return self

    def click_login_button(self):
        self.click(self.login_button)
        return self

    def login(self, username: str, password: str):
        self.fill_username(username)
        self.fill(self.password_input, password)
        self.click_login_button()
        return self

    def error_message_has_text(self, message: str):
        expect(self.error_message).to_have_text(message), "TODO"
        return self
