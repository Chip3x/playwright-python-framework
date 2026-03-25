from playwright.sync_api import Locator, Page, expect

from pages.components.base_component import BaseComponent


class ProductCard(BaseComponent):
    def __init__(self, page: Page, root: Locator):
        super().__init__(page)
        self.root = root

        self.name = root.locator('[data-test="inventory-item-name"]')
        self.description = root.locator('[data-test="inventory-item-desc"]')
        self.price = root.locator('[data-test="inventory-item-price"]')
        self.image = root.locator('img.inventory_item_img')
        self.add_to_cart_button = root.locator('button[data-test^="add-to-cart"]')
        self.remove_button = root.locator('button[data-test^="remove"]')
        self.action_button = root.locator("button")

    def has_required_elements(self):
        expect(self.name).to_be_visible()
        expect(self.name).not_to_have_text("")

        expect(self.description).to_be_visible()
        expect(self.description).not_to_have_text("")

        expect(self.price).to_be_visible()
        expect(self.price).to_contain_text("$")

        expect(self.image).to_be_visible()
        expect(self.action_button).to_be_visible()
        return self

    def add_to_cart(self):
        self.click(self.add_to_cart_button)
        return self

    def has_add_to_cart_button(self):
        expect(self.add_to_cart_button).to_be_visible()
        return self

    def has_remove_button(self):
        expect(self.remove_button).to_be_visible()
        return self

    def title_has_text(self, expected_name: str):
        expect(self.name).to_have_text(expected_name)
        return self

    def get_name(self) -> str:
        return self.name.inner_text()

    def get_price(self) -> float:
        return float(self.price.inner_text().replace("$", ""))
