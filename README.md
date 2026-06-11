# OSINT Dashboard

![CI](https://github.com/YOUR_USERNAME/osint-dashboard/actions/workflows/playwright.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Playwright](https://img.shields.io/badge/Playwright-1.44-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

A browser-based open source intelligence (OSINT) toolkit with a full Playwright + Pytest automation test suite. Built as a QA Automation portfolio project demonstrating the **Page Object Model**, live API testing, and CI/CD integration.

---

## Features

| Module | What it does |
|---|---|
| **Social footprint** | Generates direct profile URLs for a username across 12 platforms (GitHub, LinkedIn, Twitter/X, Instagram, Reddit, YouTube, and more) |
| **IP lookup** | Geolocates any IPv4 address via `ip-api.com` — country, city, ISP, proxy/hosting detection |
| **Domain / DNS** | Fetches A, MX, and NS records for any domain using Google's DNS-over-HTTPS API |
| **Email intel** | Parses email structure, classifies domain type (personal/corporate/disposable), and verifies deliverability via live MX lookup |

---

## Tech stack

- **Frontend** — Vanilla HTML/CSS/JS, Tabler Icons, no build step
- **Test framework** — Python · Playwright · Pytest
- **Pattern** — Page Object Model (POM)
- **CI/CD** — GitHub Actions

---

## Project structure

```
osint-dashboard/
├── index.html                        # Main dashboard UI
├── requirements.txt
├── pytest.ini
├── .github/
│   └── workflows/
│       └── playwright.yml            # GitHub Actions CI
└── tests/
    ├── conftest.py                   # Shared fixtures (browser, server, page)
    ├── pages/
    │   ├── base_page.py              # Shared Playwright helpers
    │   └── osint_dashboard_page.py  # Page Object for OSINT Dashboard
    └── test_cases/
        ├── test_navigation.py        # Tab switching, page load (12 tests)
        ├── test_social_footprint.py  # Social search + link generation (8 tests)
        ├── test_ip_lookup.py         # IP geolocation + network intel (8 tests)
        └── test_domain_email.py      # DNS records + email analysis (16 tests)
```

---

## Running locally

**1. Clone and install**

```bash
git clone https://github.com/YOUR_USERNAME/osint-dashboard.git
cd osint-dashboard
pip install -r requirements.txt
playwright install chromium
```

**2. Start a local HTTP server** (needed for tests)

```bash
python -m http.server 8080
```

**3. Run all tests**

```bash
pytest
```

**4. Run only fast tests (no live API calls)**

```bash
pytest -m "not slow"
```

**5. Run a specific module**

```bash
pytest tests/test_cases/test_navigation.py -v
```

---

## Test coverage

| Test file | Tests | API calls |
|---|---|---|
| `test_navigation.py` | 12 | None |
| `test_social_footprint.py` | 8 | None |
| `test_ip_lookup.py` | 8 | `ip-api.com` |
| `test_domain_email.py` | 16 | `dns.google` |
| **Total** | **44** | — |

---

## APIs used

| API | Purpose | Auth |
|---|---|---|
| [ip-api.com](http://ip-api.com/json/) | IP geolocation | None (free tier) |
| [dns.google](https://dns.google/resolve) | DNS-over-HTTPS lookups | None |

> Both APIs are free and require no API key for standard use.

---

## Skills demonstrated

- Page Object Model (POM) with a shared `BasePage` helper class
- `data-testid` attribute strategy for stable test selectors
- Pytest fixtures with session/function scoping
- Live API integration tests with timeout handling
- CI/CD pipeline with GitHub Actions
- Test separation: fast unit-style tests vs. slow API-dependent tests via `pytest.mark`

---

## Author

**Hope Sinha** — QA Automation Engineer  
[LinkedIn](https://linkedin.com/in/YOUR_PROFILE) · [GitHub](https://github.com/YOUR_USERNAME)

---

## License

MIT
