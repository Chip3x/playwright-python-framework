from playwright.sync_api import expect

from pages.components.base_component import BaseComponent


class HeaderComponent(BaseComponent):

    def __init__(self, page):
        super().__init__(page)

        self.title = page.locator('[data-test = "primary-header"] .app_logo')
        self.menu_button = page.locator('#react-burger-menu-btn')
        self.cart_button = page.locator('[data-test = "shopping-cart-link"]')
        self.shopping_cart_badge = page.locator('[data-test = "shopping-cart-badge"]')

    def is_displayed(self):
        expect(self.menu_button).to_be_visible()
        expect(self.title).to_be_visible()
        expect(self.cart_button).to_be_visible()
        return self

    def click_menu_button(self):
        self.click(self.menu_button)
        return self

    def open_menu(self):
        self.click_menu_button()
        return self

    def click_cart_button(self):
        self.click(self.cart_button)
        return self

    def title_has_text(self, text: str):
        expect(self.title).to_have_text(text)
        return self

    def get_cart_badge_count(self):
        return int(self.shopping_cart_badge.inner_text())

    def shopping_cart_badge_has_count(self, count: int):
        expect(self.shopping_cart_badge).to_have_text(str(count))
        return self

    def shopping_cart_badge_is_hidden(self):
        expect(self.shopping_cart_badge).to_be_hidden()
        return self
