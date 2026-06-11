"""
test_ip_lookup.py

Tests for the IP Lookup tab of the OSINT Dashboard.
Covers: valid IP resolution, Google DNS IP, empty state, network info cards.

Note: These tests make live calls to ip-api.com.
Mark slow tests with @pytest.mark.slow if you want to skip in CI.
"""
import pytest
from tests.pages import OSINTDashboardPage


class TestIPLookupTab:
    """IP geolocation lookup — functional and integration tests."""

    def test_default_empty_state(self, dashboard: OSINTDashboardPage):
        """IP tab shows empty state before any lookup."""
        dashboard.click_tab("ip")
        results = dashboard.page.get_by_test_id("ip-results")
        assert "ip address" in results.inner_text().lower() or \
               "geolocate" in results.inner_text().lower()

    @pytest.mark.slow
    def test_google_dns_ip_returns_geo_card(self, dashboard: OSINTDashboardPage):
        """Looking up 8.8.8.8 (Google DNS) renders the geo card."""
        dashboard.lookup_ip("8.8.8.8")
        dashboard.wait_for_ip_results(timeout=12000)
        assert dashboard.ip_geo_card_visible()

    @pytest.mark.slow
    def test_google_dns_ip_address_displayed(self, dashboard: OSINTDashboardPage):
        """The queried IP matches what is displayed."""
        dashboard.lookup_ip("8.8.8.8")
        dashboard.wait_for_ip_results(timeout=12000)
        displayed = dashboard.get_ip_address()
        assert displayed == "8.8.8.8", f"Expected '8.8.8.8', got '{displayed}'"

    @pytest.mark.slow
    def test_google_dns_country_is_usa(self, dashboard: OSINTDashboardPage):
        """8.8.8.8 is located in the United States."""
        dashboard.lookup_ip("8.8.8.8")
        dashboard.wait_for_ip_results(timeout=12000)
        country = dashboard.get_ip_country()
        assert "United States" in country, f"Unexpected country: {country}"

    @pytest.mark.slow
    def test_network_info_card_is_shown(self, dashboard: OSINTDashboardPage):
        """Both geo and network intel cards are shown after a valid lookup."""
        dashboard.lookup_ip("1.1.1.1")
        dashboard.wait_for_ip_results(timeout=12000)
        assert dashboard.ip_geo_card_visible()
        assert dashboard.ip_network_card_visible()

    @pytest.mark.slow
    def test_cloudflare_dns_isp_contains_cloudflare(self, dashboard: OSINTDashboardPage):
        """1.1.1.1 ISP includes Cloudflare."""
        dashboard.lookup_ip("1.1.1.1")
        dashboard.wait_for_ip_results(timeout=12000)
        isp = dashboard.get_ip_isp()
        assert "cloudflare" in isp.lower(), f"Unexpected ISP: {isp}"

    def test_invalid_ip_shows_error(self, dashboard: OSINTDashboardPage):
        """An invalid IP string results in an error message (not a crash)."""
        dashboard.lookup_ip("999.999.999.999")
        dashboard.page.wait_for_timeout(6000)
        results_text = dashboard.page.get_by_test_id("ip-results").inner_text().lower()
        # Either API returns an error message, or the cards are not shown
        assert "failed" in results_text or not dashboard.ip_geo_card_visible()

    def test_enter_key_triggers_lookup(self, dashboard: OSINTDashboardPage):
        """Pressing Enter in the IP input field triggers the lookup."""
        dashboard.click_tab("ip")
        dashboard.fill_input("ip-input", "8.8.8.8")
        dashboard.page.get_by_test_id("ip-input").press("Enter")
        dashboard.wait_for_ip_results(timeout=12000)
        assert dashboard.ip_geo_card_visible()
