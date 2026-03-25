import pytest
from playwright.sync_api import Page, sync_playwright, Browser, BrowserContext

from config import settings
from pages.app import Pages

SUPPORTED_BROWSERS = {"chromium", "firefox", "webkit"}


@pytest.fixture(scope="session")
def browser() -> Browser:
    with sync_playwright() as playwright:
        if settings.browser not in SUPPORTED_BROWSERS:
            raise ValueError(
                f"Unsupported browser: '{settings.browser}'. "
                f"Supported browsers: {', '.join(sorted(SUPPORTED_BROWSERS))}"
            )

        if settings.browser == "chromium":
            browser = playwright.chromium.launch(headless=settings.headless)
        elif settings.browser == "firefox":
            browser = playwright.firefox.launch(headless=settings.headless)
        else:
            browser = playwright.webkit.launch(headless=settings.headless)
        yield browser
        browser.close()


@pytest.fixture
def browser_context(browser: Browser) -> BrowserContext:
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture
def page(browser_context: BrowserContext) -> Page:
    page = browser_context.new_page()
    yield page
    page.close()


@pytest.fixture
def pages(page: Page) -> Pages:
    return Pages(page)

@pytest.fixture
def logged_in_pages(pages: Pages) -> Pages:
    pages.login_page.open()
    pages.login_page.login("standard_user", "secret_sauce")
    return pages
