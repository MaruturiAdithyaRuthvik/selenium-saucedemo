"""
Shared pytest fixtures. conftest.py is auto-discovered by pytest —
any test file in tests/ can use the `driver` fixture without importing it.
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    options = Options()

    # HEADLESS is set to "true" automatically by the GitHub Actions workflow.
    # Locally it defaults to false, so you SEE the browser click around —
    # useful for debugging and for recording a demo video.
    headless = os.environ.get("HEADLESS", "false").lower() == "true"
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)
    drv.maximize_window()

    yield drv

    drv.quit()
