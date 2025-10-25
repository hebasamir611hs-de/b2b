import pytest
import allure
from playwright.sync_api import sync_playwright, Page
from config.config import Config

@pytest.fixture(scope="session")
def browser_context_args(pytestconfig):
    config = Config()
    return {
        "viewport": config.BROWSER_CONFIG["viewport"],
        "headless": config.BROWSER_CONFIG["headless"],
        "slow_mo": config.BROWSER_CONFIG["slow_mo"],
    }

@pytest.fixture(scope="session")
def browser_instance(browser_context_args):
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=browser_context_args["headless"],
            slow_mo=browser_context_args["slow_mo"]
        )
        yield browser
        browser.close()

@pytest.fixture
def context(browser_instance, browser_context_args):
    context = browser_instance.new_context(**browser_context_args)
    yield context
    context.close()

@pytest.fixture
def page(context):
    page = context.new_page()
    config = Config()
    page.goto(config.BASE_URL)
    page.wait_for_load_state("networkidle")
    yield page
    page.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # This hook is executed for every test.
    outcome = yield
    rep = outcome.get_result()

    # We only want to capture screenshots for failed test calls.
    if rep.when == "call" and rep.failed:
        # Get the page fixture from the test item.
        if "page" in item.fixturenames:
            page = item.funcargs["page"]
            # Take a screenshot and attach it to the Allure report.
            allure.attach(
                page.screenshot(),
                name=f"{item.name}_failure.png",
                attachment_type=allure.attachment_type.PNG
            )