from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.components.menu_component import MenuComponent
from pages.components.header_component import HeaderComponent


class Pages:
    def __init__(self, page):
        self.login_page = LoginPage(page)
        self.home_page = HomePage(page)
        self.cart_page = CartPage(page)
        self.menu_component = MenuComponent(page)
        self.header_component = HeaderComponent(page)
