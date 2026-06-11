"""
OSINTDashboardPage — Page Object Model for the OSINT Dashboard.

Covers all four tabs: Social Footprint, IP Lookup, Domain/DNS, Email Intel.
"""
from playwright.sync_api import Page, expect
from .base_page import BasePage


class OSINTDashboardPage(BasePage):
    """Page object for OSINT Dashboard (index.html)."""

    # --- Tab selectors ---
    TAB_SOCIAL = "#tab-social"
    TAB_IP     = "#tab-ip"
    TAB_DOMAIN = "#tab-domain"
    TAB_EMAIL  = "#tab-email"

    def __init__(self, page: Page, base_url: str = "http://localhost:8080") -> None:
        super().__init__(page)
        self.base_url = base_url

    def open(self) -> None:
        self.navigate(f"{self.base_url}/index.html")

    # ------------------------------------------------------------------ #
    # Tab navigation
    # ------------------------------------------------------------------ #

    def click_tab(self, name: str) -> None:
        """Switch to a tab by name: 'social' | 'ip' | 'domain' | 'email'."""
        tab_map = {
            "social": self.TAB_SOCIAL,
            "ip":     self.TAB_IP,
            "domain": self.TAB_DOMAIN,
            "email":  self.TAB_EMAIL,
        }
        self.page.locator(tab_map[name]).click()

    def active_tab(self) -> str:
        """Returns the id of the currently active tab button."""
        return self.page.locator(".tab.active").get_attribute("id")

    # ------------------------------------------------------------------ #
    # Social Footprint
    # ------------------------------------------------------------------ #

    def search_social(self, username: str) -> None:
        self.fill_input("social-input", username)
        self.click_button("social-search-btn")

    def social_results_visible(self) -> bool:
        return self.is_visible("social-results")

    def social_grid_card_count(self) -> int:
        self.page.wait_for_selector("[data-testid='social-grid'] .social-card", timeout=5000)
        return self.page.locator("[data-testid='social-grid'] .social-card").count()

    def get_social_card_link(self, platform: str) -> str:
        """Return the href of a specific platform card (e.g. 'github')."""
        card = self.page.locator(f"[data-platform='{platform.lower()}']")
        return card.get_attribute("href")

    # ------------------------------------------------------------------ #
    # IP Lookup
    # ------------------------------------------------------------------ #

    def lookup_ip(self, ip: str = "") -> None:
        self.click_tab("ip")
        if ip:
            self.fill_input("ip-input", ip)
        self.click_button("ip-lookup-btn")

    def wait_for_ip_results(self, timeout: int = 10000) -> None:
        self.page.wait_for_selector("[data-testid='ip-geo-card']", timeout=timeout)

    def get_ip_address(self) -> str:
        return self.get_text("ip-address")

    def get_ip_country(self) -> str:
        return self.get_text("ip-country")

    def get_ip_city(self) -> str:
        return self.get_text("ip-city")

    def get_ip_isp(self) -> str:
        return self.get_text("ip-isp")

    def ip_geo_card_visible(self) -> bool:
        return self.is_visible("ip-geo-card")

    def ip_network_card_visible(self) -> bool:
        return self.is_visible("ip-network-card")

    # ------------------------------------------------------------------ #
    # Domain / DNS Lookup
    # ------------------------------------------------------------------ #

    def lookup_domain(self, domain: str) -> None:
        self.click_tab("domain")
        self.fill_input("domain-input", domain)
        self.click_button("domain-lookup-btn")

    def wait_for_dns_results(self, timeout: int = 10000) -> None:
        self.page.wait_for_selector("[data-testid='dns-a-card']", timeout=timeout)

    def get_a_records(self) -> list[str]:
        self.page.wait_for_selector("[data-testid='dns-a-list'] li", timeout=8000)
        items = self.page.locator("[data-testid='dns-a-list'] li").all()
        return [item.inner_text() for item in items]

    def get_mx_records(self) -> list[str]:
        items = self.page.locator("[data-testid='dns-mx-list'] li").all()
        return [item.inner_text() for item in items]

    def get_ns_records(self) -> list[str]:
        items = self.page.locator("[data-testid='dns-ns-list'] li").all()
        return [item.inner_text() for item in items]

    def dns_a_card_visible(self) -> bool:
        return self.is_visible("dns-a-card")

    # ------------------------------------------------------------------ #
    # Email Intel
    # ------------------------------------------------------------------ #

    def analyse_email(self, email: str) -> None:
        self.click_tab("email")
        self.fill_input("email-input", email)
        self.click_button("email-analyse-btn")

    def wait_for_email_results(self, timeout: int = 8000) -> None:
        self.page.wait_for_selector("[data-testid='email-structure-card']", timeout=timeout)

    def get_email_user(self) -> str:
        return self.get_text("email-user")

    def get_email_domain(self) -> str:
        return self.get_text("email-domain")

    def get_email_type(self) -> str:
        return self.get_text("email-type")

    def email_structure_card_visible(self) -> bool:
        return self.is_visible("email-structure-card")

    def email_dns_card_visible(self) -> bool:
        return self.is_visible("email-dns-card")
