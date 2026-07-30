import pytest
from config.settings import BASE_URL, USERNAME, PASSWORD


# Browser Launch Configuration
@pytest.fixture(scope="session")
def browser_type_launch_args():
    return {
        "headless": False,
        "args": ["--start-maximized"]
    }


# Browser Context Configuration
@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": None,
        "ignore_https_errors": True,
        "accept_downloads": True
    }


# Open Application
@pytest.fixture
def launch_app(page):
    page.goto(BASE_URL)
    yield page


# Logged-in Session
@pytest.fixture
def logged_in_page(page):

    page.goto(BASE_URL)

    # Update these locators according to your application
    page.fill("#username", USERNAME)
    page.fill("#password", PASSWORD)
    page.click("#login")

    page.wait_for_load_state("networkidle")

    yield page


# Playwright Trace Collection
@pytest.fixture
def tracing(context):

    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )

    yield

    context.tracing.stop(
        path="reports/traces/trace.zip"
    )


