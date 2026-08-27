# SauceDemo Selenium + Pytest Automation Suite

End-to-end UI regression suite for [saucedemo.com](https://www.saucedemo.com/), a purpose-built
site for practicing test automation. Built with **Selenium WebDriver**, **pytest**, and the
**Page Object Model (POM)** design pattern, with a **GitHub Actions CI pipeline** that runs the
full suite headlessly on every push.

## What it covers

- **Login** — valid login, four invalid-credential scenarios (data-driven via `@pytest.mark.parametrize`),
  and the locked-out-user case.
- **Products & Cart** — adding single/multiple items, cart badge count accuracy, price sorting
  validation, and cart persistence across pages.
- **Checkout** — full happy-path checkout (cart → info → overview → confirmation) and a
  validation-error path for missing required fields.

10 test cases total across 3 test files.

## Project structure

```
pages/         Page Object classes (one per screen, locators + actions)
tests/
├── conftest.py     pytest fixture: WebDriver setup/teardown, headless toggle
├── test_login.py
├── test_products.py
└── test_checkout.py
.github/workflows/selenium-tests.yml   CI pipeline (GitHub Actions)
requirements.txt                        pip dependencies
pytest.ini                              pytest config (also generates an HTML report)
```

## Design decisions worth noting in an interview

- **Page Object Model** — locators live in page classes, not in tests, so a UI change means
  editing one file instead of every test that touches that screen.
- **webdriver-manager** — resolves the correct chromedriver binary automatically; no manually
  downloaded driver binaries or hardcoded paths, so the suite runs the same way on any machine
  or CI runner.
- **Explicit waits only** — `BasePage` centralizes `WebDriverWait`; no `time.sleep()` anywhere,
  which is what makes the suite reliable instead of flaky.
- **Headless toggle via env var** — `HEADLESS=true` (set automatically in CI) runs Chrome
  headless; local runs default to a visible browser for debugging.
- **Data-driven testing** — `test_login.py` uses `@pytest.mark.parametrize` to run the same test
  logic against four credential combinations instead of copy-pasting near-identical tests.
- **pytest fixtures for setup** — each test file has a fixture (e.g. `products_page`) that
  handles login so individual tests stay focused on what they're actually verifying.

## Running it locally

Requirements: Python 3.9+, Google Chrome installed.

```bash
pip install -r requirements.txt
pytest
```

An HTML report (`report.html`) is generated automatically — open it in a browser to see a
readable pass/fail summary instead of raw terminal output.

## Continuous Integration

Every push to `main` (and every pull request) triggers `.github/workflows/selenium-tests.yml`,
which runs the full suite headlessly on GitHub's Ubuntu runner and uploads the HTML report as a
build artifact. Once pushed, this shows up as a pass/fail check on the repo — real, ongoing proof
the suite works, not a one-time screenshot.

## Note on this build

This suite was written following standard Selenium 4 / pytest conventions and saucedemo.com's
well-documented, stable element IDs. It has **not been executed in the environment that generated
it** (no browser/network access there) — run `pytest` locally once before pushing, so any
environment-specific hiccup (Chrome version, etc.) is caught before it's live on your GitHub with
CI turned on.
