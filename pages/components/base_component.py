from playwright.sync_api import Locator, Page

from config import settings


class BaseComponent:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = settings.timeout

    @property
    def component_name(self):
        return self.__class__.__name__

    def locator(self, selector: str):
        return self.page.locator(selector)

    def resolve_locator(self, target: str | Locator) -> Locator:
        if isinstance(target, Locator):
            return target
        return self.locator(target)

    def click(self, target: str | Locator):
        self.resolve_locator(target).click()
        return self

    def wait_for(self, target: str | Locator, state: str = "visible"):
        self.resolve_locator(target).wait_for(state=state, timeout=self.timeout)
        return self
