"""
test_navigation.py

Tests for page load, tab switching, and general UI behaviour.
"""
import pytest
from tests.pages import OSINTDashboardPage


class TestNavigation:
    """Page load and tab navigation tests."""

    def test_page_title_is_correct(self, dashboard: OSINTDashboardPage):
        """Page title is 'OSINT Dashboard'."""
        assert dashboard.get_title() == "OSINT Dashboard"

    def test_social_tab_is_active_on_load(self, dashboard: OSINTDashboardPage):
        """Social footprint tab is active by default on page load."""
        active = dashboard.active_tab()
        assert active == "tab-social", f"Expected tab-social to be active, got {active}"

    def test_switch_to_ip_tab(self, dashboard: OSINTDashboardPage):
        """Clicking the IP tab makes it active."""
        dashboard.click_tab("ip")
        assert dashboard.active_tab() == "tab-ip"

    def test_switch_to_domain_tab(self, dashboard: OSINTDashboardPage):
        """Clicking the Domain tab makes it active."""
        dashboard.click_tab("domain")
        assert dashboard.active_tab() == "tab-domain"

    def test_switch_to_email_tab(self, dashboard: OSINTDashboardPage):
        """Clicking the Email tab makes it active."""
        dashboard.click_tab("email")
        assert dashboard.active_tab() == "tab-email"

    def test_switch_back_to_social_tab(self, dashboard: OSINTDashboardPage):
        """Can switch back to social tab after switching away."""
        dashboard.click_tab("ip")
        dashboard.click_tab("social")
        assert dashboard.active_tab() == "tab-social"

    def test_social_panel_visible_on_load(self, dashboard: OSINTDashboardPage):
        """Social panel is displayed on page load."""
        assert dashboard.page.locator("#panel-social").is_visible()
        assert not dashboard.page.locator("#panel-ip").is_visible()

    def test_ip_panel_visible_after_tab_click(self, dashboard: OSINTDashboardPage):
        """IP panel becomes visible after clicking IP tab."""
        dashboard.click_tab("ip")
        assert dashboard.page.locator("#panel-ip").is_visible()
        assert not dashboard.page.locator("#panel-social").is_visible()

    def test_domain_panel_visible_after_tab_click(self, dashboard: OSINTDashboardPage):
        """Domain panel becomes visible after clicking Domain tab."""
        dashboard.click_tab("domain")
        assert dashboard.page.locator("#panel-domain").is_visible()

    def test_email_panel_visible_after_tab_click(self, dashboard: OSINTDashboardPage):
        """Email panel becomes visible after clicking Email tab."""
        dashboard.click_tab("email")
        assert dashboard.page.locator("#panel-email").is_visible()

    def test_header_is_present(self, dashboard: OSINTDashboardPage):
        """Dashboard header with title text is rendered."""
        header = dashboard.page.locator("#header")
        assert header.is_visible()
        assert "OSINT" in header.inner_text()

    def test_footer_shows_portfolio_credit(self, dashboard: OSINTDashboardPage):
        """Footer contains portfolio attribution text."""
        footer = dashboard.page.locator("footer")
        assert footer.is_visible()
        footer_text = footer.inner_text().lower()
        assert "portfolio" in footer_text or "playwright" in footer_text
