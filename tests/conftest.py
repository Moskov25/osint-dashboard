"""
conftest.py — Pytest fixtures shared across all test modules.
"""
import subprocess
import time
import pytest
from playwright.sync_api import sync_playwright, Page, BrowserContext
from tests.pages import OSINTDashboardPage

BASE_URL = "http://localhost:8080"


@pytest.fixture(scope="session")
def http_server():
    """Spin up a local HTTP server for the duration of the test session."""
    proc = subprocess.Popen(
        ["python", "-m", "http.server", "8080"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(1)
    yield BASE_URL
    proc.terminate()


@pytest.fixture(scope="session")
def browser_session():
    """Launch a single browser for the full session."""
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser_session) -> Page:
    """Fresh browser context + page per test (clean state)."""
    context: BrowserContext = browser_session.new_context()
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def dashboard(page, http_server) -> OSINTDashboardPage:
    """Instantiated + opened OSINTDashboardPage per test."""
    d = OSINTDashboardPage(page, base_url=http_server)
    d.open()
    return d
