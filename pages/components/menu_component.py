from pages.components.base_component import BaseComponent


class MenuComponent(BaseComponent):

    def __init__(self, page):
        super().__init__(page)
        self.all_items_link = page.locator('[data-test="inventory-sidebar-link"]')
        self.about_link = page.locator('[data-test="about-sidebar-link"]')
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')
        self.reset_app_state_link = page.locator('[data-test="reset-sidebar-link"]')
        self.close_button = page.get_by_role('button', name='Close Menu')

    def is_opened(self):
        self.wait_for(self.all_items_link)
        self.wait_for(self.about_link)
        self.wait_for(self.logout_link)
        self.wait_for(self.reset_app_state_link)
        return self

    def click_all_items_link(self):
        self.click(self.all_items_link)
        return self

    def click_about_link(self):
        self.click(self.about_link)
        return self

    def click_logout_link(self):
        self.click(self.logout_link)
        return self

    def click_reset_app_state_link(self):
        self.click(self.reset_app_state_link)
        return self

    def click_close_button(self):
        self.click(self.close_button)
        return self

