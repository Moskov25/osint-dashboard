"""
test_domain_dns.py

Tests for the Domain/DNS and Email Intel tabs.
"""
import pytest
from tests.pages import OSINTDashboardPage


class TestDomainDNSTab:
    """DNS record lookup — functional and integration tests."""

    def test_default_empty_state(self, dashboard: OSINTDashboardPage):
        """Domain tab shows empty state before any lookup."""
        dashboard.click_tab("domain")
        results = dashboard.page.get_by_test_id("domain-results")
        assert "domain" in results.inner_text().lower()

    @pytest.mark.slow
    def test_github_com_a_records_returned(self, dashboard: OSINTDashboardPage):
        """github.com lookup returns at least one A record."""
        dashboard.lookup_domain("github.com")
        dashboard.wait_for_dns_results(timeout=12000)
        a_records = dashboard.get_a_records()
        assert len(a_records) >= 1, "Expected at least one A record"

    @pytest.mark.slow
    def test_a_records_are_valid_ipv4(self, dashboard: OSINTDashboardPage):
        """A records returned for github.com contain IPv4 addresses."""
        import re
        dashboard.lookup_domain("github.com")
        dashboard.wait_for_dns_results(timeout=12000)
        a_records = dashboard.get_a_records()
        ipv4_pattern = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")
        for rec in a_records:
            assert ipv4_pattern.match(rec.strip()), f"Not a valid IPv4: {rec}"

    @pytest.mark.slow
    def test_google_com_mx_records_returned(self, dashboard: OSINTDashboardPage):
        """google.com lookup returns at least one MX record."""
        dashboard.lookup_domain("google.com")
        dashboard.wait_for_dns_results(timeout=12000)
        mx_records = dashboard.get_mx_records()
        assert len(mx_records) >= 1, "Expected at least one MX record"

    @pytest.mark.slow
    def test_ns_records_returned(self, dashboard: OSINTDashboardPage):
        """NS records are returned for a well-known domain."""
        dashboard.lookup_domain("cloudflare.com")
        dashboard.wait_for_dns_results(timeout=12000)
        ns_records = dashboard.get_ns_records()
        assert len(ns_records) >= 1, "Expected at least one NS record"

    @pytest.mark.slow
    def test_all_three_dns_cards_visible(self, dashboard: OSINTDashboardPage):
        """All three DNS record cards (A, MX, NS) are rendered."""
        dashboard.lookup_domain("github.com")
        dashboard.wait_for_dns_results(timeout=12000)
        assert dashboard.is_visible("dns-a-card")
        assert dashboard.is_visible("dns-mx-card")
        assert dashboard.is_visible("dns-ns-card")

    def test_url_with_https_prefix_is_cleaned(self, dashboard: OSINTDashboardPage):
        """Entering a URL with https:// prefix still resolves correctly."""
        dashboard.click_tab("domain")
        dashboard.fill_input("domain-input", "https://github.com/someuser")
        dashboard.click_button("domain-lookup-btn")
        dashboard.wait_for_dns_results(timeout=12000)
        assert dashboard.dns_a_card_visible()

    def test_enter_key_triggers_lookup(self, dashboard: OSINTDashboardPage):
        """Pressing Enter in the domain input field triggers the lookup."""
        dashboard.click_tab("domain")
        dashboard.fill_input("domain-input", "github.com")
        dashboard.page.get_by_test_id("domain-input").press("Enter")
        dashboard.wait_for_dns_results(timeout=12000)
        assert dashboard.dns_a_card_visible()


class TestEmailIntelTab:
    """Email intel analysis — functional tests."""

    def test_default_empty_state(self, dashboard: OSINTDashboardPage):
        """Email tab shows empty state before any analysis."""
        dashboard.click_tab("email")
        results = dashboard.page.get_by_test_id("email-results")
        assert "email" in results.inner_text().lower()

    def test_gmail_address_parsed_correctly(self, dashboard: OSINTDashboardPage):
        """Gmail address splits into correct user and domain."""
        dashboard.analyse_email("hope.sinha@gmail.com")
        dashboard.wait_for_email_results()
        assert dashboard.get_email_user() == "hope.sinha"
        assert dashboard.get_email_domain() == "gmail.com"

    def test_gmail_classified_as_personal(self, dashboard: OSINTDashboardPage):
        """Gmail address is classified as Personal / free."""
        dashboard.analyse_email("testuser@gmail.com")
        dashboard.wait_for_email_results()
        email_type = dashboard.get_email_type()
        assert "personal" in email_type.lower() or "free" in email_type.lower(), \
            f"Unexpected type: {email_type}"

    def test_disposable_email_flagged(self, dashboard: OSINTDashboardPage):
        """Mailinator address is flagged as Disposable."""
        dashboard.analyse_email("throwaway@mailinator.com")
        dashboard.wait_for_email_results()
        email_type = dashboard.get_email_type()
        assert "disposable" in email_type.lower(), f"Expected disposable, got: {email_type}"

    def test_corporate_email_flagged_correctly(self, dashboard: OSINTDashboardPage):
        """Custom domain email is classified as Corporate / custom."""
        dashboard.analyse_email("jane@anthropic.com")
        dashboard.wait_for_email_results()
        email_type = dashboard.get_email_type()
        assert "corporate" in email_type.lower() or "custom" in email_type.lower(), \
            f"Unexpected type: {email_type}"

    def test_email_structure_card_is_visible(self, dashboard: OSINTDashboardPage):
        """Email structure card is rendered after analysis."""
        dashboard.analyse_email("test@example.com")
        dashboard.wait_for_email_results()
        assert dashboard.email_structure_card_visible()
        assert dashboard.email_dns_card_visible()

    def test_enter_key_triggers_analysis(self, dashboard: OSINTDashboardPage):
        """Pressing Enter in the email input triggers the analysis."""
        dashboard.click_tab("email")
        dashboard.fill_input("email-input", "test@gmail.com")
        dashboard.page.get_by_test_id("email-input").press("Enter")
        dashboard.wait_for_email_results()
        assert dashboard.email_structure_card_visible()

    def test_yahoo_mail_classified_as_personal(self, dashboard: OSINTDashboardPage):
        """Yahoo address is classified as Personal / free."""
        dashboard.analyse_email("someone@yahoo.com")
        dashboard.wait_for_email_results()
        email_type = dashboard.get_email_type()
        assert "personal" in email_type.lower() or "free" in email_type.lower()
