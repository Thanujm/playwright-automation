import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(params=["chromium", "firefox", "webkit"])
def setup_browser(request):
    with sync_playwright() as p:
        browser_type = request.param

        browser = getattr(p, browser_type).launch(headless=False, slow_mo=200)
        context = browser.new_context()
        page = context.new_page()

        yield page
        context.close()

