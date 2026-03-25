import pytest


class TestAddProductsToCart:

    @pytest.mark.regression
    @pytest.mark.parametrize("username, password", [("standard_user", "secret_sauce")])
    def test_add_products_to_cart(self, pages, username, password):
        pages.login_page.open()
        pages.login_page.login(username, password)
        pages.home_page.has_expected_url()



