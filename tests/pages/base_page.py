"""
Base Page class — shared Playwright helpers for all page objects.
"""
from playwright.sync_api import Page, expect


class BasePage:
    """Base class providing shared helpers used by all page objects."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def navigate(self, url: str) -> None:
        self.page.goto(url)

    def get_title(self) -> str:
        return self.page.title()

    def wait_for_selector(self, selector: str, timeout: int = 5000):
        return self.page.wait_for_selector(selector, timeout=timeout)

    def fill_input(self, testid: str, value: str) -> None:
        self.page.get_by_test_id(testid).fill(value)

    def click_button(self, testid: str) -> None:
        self.page.get_by_test_id(testid).click()

    def get_text(self, testid: str) -> str:
        return self.page.get_by_test_id(testid).inner_text()

    def is_visible(self, testid: str) -> bool:
        return self.page.get_by_test_id(testid).is_visible()
