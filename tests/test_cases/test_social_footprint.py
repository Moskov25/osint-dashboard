"""
test_social_footprint.py

Tests for the Social Footprint tab of the OSINT Dashboard.
Covers: input validation, platform card rendering, link structure, empty state.
"""
import pytest
from tests.pages import OSINTDashboardPage


class TestSocialFootprintTab:
    """Social footprint search — functional tests."""

    def test_default_empty_state_is_visible(self, dashboard: OSINTDashboardPage):
        """On load, the social results area shows the empty-state prompt."""
        results = dashboard.page.get_by_test_id("social-results")
        assert results.is_visible()
        assert "username" in results.inner_text().lower()

    def test_search_renders_platform_cards(self, dashboard: OSINTDashboardPage):
        """Searching a username renders 12 platform cards."""
        dashboard.search_social("johndoe")
        count = dashboard.social_grid_card_count()
        assert count == 12, f"Expected 12 platform cards, got {count}"

    def test_github_card_contains_correct_url(self, dashboard: OSINTDashboardPage):
        """GitHub card href points to the correct profile URL."""
        username = "hope_sinha"
        dashboard.search_social(username)
        # Wait for cards to render
        dashboard.page.wait_for_selector("[data-platform='github']", timeout=5000)
        href = dashboard.get_social_card_link("github")
        assert href == f"https://github.com/{username}", f"Unexpected href: {href}"

    def test_linkedin_card_contains_correct_url(self, dashboard: OSINTDashboardPage):
        """LinkedIn card href uses /in/ path prefix."""
        dashboard.search_social("testuser")
        dashboard.page.wait_for_selector("[data-platform='linkedin / x']", timeout=5000)
        href = dashboard.get_social_card_link("linkedin")
        assert "linkedin.com/in/testuser" in href

    def test_platform_cards_are_external_links(self, dashboard: OSINTDashboardPage):
        """All platform cards open in a new tab (target=_blank)."""
        dashboard.search_social("osinttest")
        dashboard.page.wait_for_selector("[data-testid='social-grid'] .social-card", timeout=5000)
        cards = dashboard.page.locator("[data-testid='social-grid'] .social-card").all()
        for card in cards:
            assert card.get_attribute("target") == "_blank", \
                f"Card '{card.get_attribute('data-platform')}' missing target=_blank"

    def test_username_with_spaces_is_handled(self, dashboard: OSINTDashboardPage):
        """Usernames with spaces do not break the URL generation."""
        dashboard.search_social("john doe")
        count = dashboard.social_grid_card_count()
        assert count == 12

    def test_enter_key_triggers_search(self, dashboard: OSINTDashboardPage):
        """Pressing Enter in the input field triggers the search."""
        dashboard.fill_input("social-input", "entertest")
        dashboard.page.get_by_test_id("social-input").press("Enter")
        count = dashboard.social_grid_card_count()
        assert count == 12

    def test_osint_note_card_is_shown(self, dashboard: OSINTDashboardPage):
        """An OSINT note card appears after a search."""
        dashboard.search_social("anyuser")
        dashboard.page.wait_for_selector("[data-testid='social-grid']", timeout=5000)
        body = dashboard.page.locator("#social-results").inner_text()
        assert "sherlock" in body.lower() or "osint" in body.lower()
