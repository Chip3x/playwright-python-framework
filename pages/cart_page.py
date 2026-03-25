from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from pages.components.header_component import HeaderComponent
from pages.components.product_card_component import ProductCard


class CartPage(BasePage):
    URL = "/cart.html"

    def __init__(self, page: Page):
        super().__init__(page)

        self.product_cards_list = page.locator('[data-test="cart-list"]')
        self.product_card = page.locator('[data-test="inventory-item"]')
        self.product_prices = page.locator('[data-test="inventory-item-price"]')
        self.remove_product_button = page.locator('[data-test="remove-sauce-labs-backpack"]')

        self.continue_shopping_button = page.locator('[data-test="continue-shopping"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

        self.header = HeaderComponent(page)

    def is_opened(self):
        self.header.is_displayed()
        expect(self.product_cards_list).to_be_visible()
        return self

    def click_continue_shopping(self):
        self.click(self.continue_shopping_button)
        return self

    def click_checkout(self):
        self.click(self.checkout_button)
        return self

    def get_products_count(self) -> int:
        return self.product_card.count()

    def get_product_card_by_index(self, index: int) -> ProductCard:
        return ProductCard(self.page, self.product_card.nth(index))

    def get_product_prices(self) -> list[float]:
        prices = self.product_prices.all_inner_texts()
        return [float(price.replace("$", "")) for price in prices]

    def product_cards_display_required_elements(self):
        product_count = self.get_products_count()
        assert product_count > 0, "Inventory list is empty"

        for i in range(product_count):
            self.get_product_card_by_index(i).has_required_elements().has_remove_button()

        return self
