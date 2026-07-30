import pytest
import os
import re
import allure
from fixtures.browser_fixture import *
from fixtures.api_fixture import *


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page")

    if not page:
        return

    try:
        if page.is_closed():
            return

        os.makedirs("reports/screenshots", exist_ok=True)

        filename = re.sub(
            r"[^A-Za-z0-9_.-]+",
            "_",
            item.nodeid
        )

        path = f"reports/screenshots/{filename}.png"

        page.screenshot(
            path=path,
            full_page=True
        )

        allure.attach.file(
            path,
            name="Failure Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    except Exception as e:
        print(f"Screenshot failed: {e}")