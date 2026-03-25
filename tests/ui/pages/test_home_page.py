import pytest
from constants.ui.product_sort_options import ProductSortOptions


class TestHomePage(object):
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_home_page_is_opened(self, logged_in_pages):
        logged_in_pages.home_page.is_opened()

    @pytest.mark.parametrize(
        "sort_option, sort_type, reverse",
        [
            pytest.param(ProductSortOptions.NAME_ASC, "name", False, id="sort-by-name-asc"),
            pytest.param(ProductSortOptions.NAME_DESC, "name", True, id="sort-by-name-desc"),
            pytest.param(ProductSortOptions.PRICE_ASC, "price", False, id="sort-by-price-asc"),
            pytest.param(ProductSortOptions.PRICE_DESC, "price", True, id="sort-by-price-desc")
        ]
    )
    @pytest.mark.regression
    def test_products_can_be_sorted(self, logged_in_pages, sort_option, sort_type, reverse):
        logged_in_pages.home_page.sort_products(sort_option)
        logged_in_pages.home_page.products_are_sorted(sort_type=sort_type, reverse=reverse)

    @pytest.mark.smoke
    def test_product_cards_display_required_elements(self, logged_in_pages):
        logged_in_pages.home_page.product_cards_display_required_elements()
