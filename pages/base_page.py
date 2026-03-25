from playwright.sync_api import Locator, Page, expect

from config import settings


class BasePage:
    URL = ""

    def __init__(self, page: Page):
        self.page = page
        self.timeout = settings.timeout

    @property
    def page_name(self):
        return self.__class__.__name__

    def open(self):
        url = f"{settings.base_url}{self.URL}"
        self.page.goto(
            url,
            timeout=settings.timeout,
            wait_until="domcontentloaded")
        return self

    def locator(self, selector: str):
        return self.page.locator(selector)

    def resolve_locator(self, target: str | Locator) -> Locator:
        if isinstance(target, Locator):
            return target
        return self.locator(target)

    def click(self, target: str | Locator):
        self.resolve_locator(target).click()
        return self

    def fill(self, target: str | Locator, value: str):
        self.resolve_locator(target).fill(value)
        return self

    def wait_for(self, target: str | Locator, state: str = "visible"):
        self.resolve_locator(target).wait_for(state=state, timeout=self.timeout)
        return self

    def current_page_has_url(self, url: str):
        expect(self.page).to_have_url(url)
        return self

    def has_expected_url(self):
        return self.current_page_has_url(f"{settings.base_url.rstrip('/')}{self.URL}")

    def wait_for_debug(self):
        self.page.wait_for_timeout(3000)
