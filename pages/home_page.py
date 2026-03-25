from constants.ui.product_sort_options import ProductSortOptions
from pages.base_page import BasePage
from pages.components.header_component import HeaderComponent
from pages.components.product_card_component import ProductCard


class HomePage(BasePage):
    URL = "/inventory.html"

    def __init__(self, page):
        super().__init__(page)

        self.product_sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.product_list = page.locator('[data-test="inventory-list"]')

        self.inventory_cards = page.locator('[data-test="inventory-item"]')
        self.product_names = page.locator('[data-test="inventory-item-name"]')
        self.product_prices = page.locator('[data-test="inventory-item-price"]')

        self.header = HeaderComponent(page)

    def is_opened(self):
        self.header.is_displayed()
        self.has_expected_url()
        self.wait_for(self.product_list)
        return self

    def get_product_names(self) -> list[str]:
        return self.product_names.all_inner_texts()

    def get_product_prices(self) -> list[float]:
        prices = self.product_prices.all_inner_texts()
        return [float(price.replace("$", "").strip()) for price in prices]

    def get_product_card_by_name(self, product_name: str) -> ProductCard:
        card_root = self.inventory_cards.filter(
            has=self.page.locator('[data-test="inventory-item-name"]', has_text=product_name)
        )

        count = card_root.count()
        if count == 0:
            raise ValueError(f"Product not found: {product_name}")
        if count > 1:
            raise ValueError(f"Found more than one product: {product_name}")

        return ProductCard(self.page, card_root)

    def product_cards_display_required_elements(self):
        product_count = self.inventory_cards.count()
        assert product_count > 0, "Inventory list is empty"

        for i in range(product_count):
            self.get_product_card_by_index(i).has_required_elements()

    def get_product_card_by_index(self, index: int) -> ProductCard:
        return ProductCard(self.page, self.inventory_cards.nth(index))

    def add_product_to_cart(self, product_name: str):
        self.get_product_card_by_name(product_name).add_to_cart()
        return self

    def product_has_add_to_cart_button(self, product_name: str):
        self.get_product_card_by_name(product_name).has_add_to_cart_button()
        return self

    def product_has_remove_button(self, product_name: str):
        self.get_product_card_by_name(product_name).has_remove_button()
        return self

    def sort_products(self, sort_option: str):
        valid_sort_options = {
            ProductSortOptions.NAME_ASC,
            ProductSortOptions.NAME_DESC,
            ProductSortOptions.PRICE_ASC,
            ProductSortOptions.PRICE_DESC,
        }
        if sort_option not in valid_sort_options:
            raise ValueError(f"Invalid sort option: {sort_option}")

        self.product_sort_dropdown.select_option(sort_option)
        return self

    def products_are_sorted(self, sort_type: str, reverse: bool = False):
        if sort_type == "price":
            actual = self.get_product_prices()
        elif sort_type == "name":
            actual = self.get_product_names()
        else:
            raise ValueError(f"Invalid sort_type: {sort_type}")

        expected = sorted(actual, reverse=reverse)
        assert actual == expected
        return self
