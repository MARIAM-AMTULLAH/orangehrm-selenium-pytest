import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path

from config import BASE_URL, USERNAME, PASSWORD, HEADLESS
from pages.login_page import LoginPage

# Screenshots of failed tests are saved here
SCREENSHOT_DIR = Path("screenshots")
SCREENSHOT_DIR.mkdir(exist_ok=True)


@pytest.fixture
def driver():

    options = Options()
    options.add_argument("--start-maximized")

    # Headless mode for CI (set HEADLESS=true); a fixed window size keeps the layout stable
    if HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1366,768")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)

    browser.get(BASE_URL)

    yield browser

    browser.quit()


@pytest.fixture
def logged_in(driver):

    page = LoginPage(driver)
    page.login(USERNAME, PASSWORD)

    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        browser = item.funcargs.get("driver")

        if browser is None:
            browser = item.funcargs.get("logged_in")

        if browser:
            browser.save_screenshot(
                str(SCREENSHOT_DIR / f"{item.name}.png")
            )