import os
import allure
from datetime import datetime


def get_timestamp():
    """
    Returns current date and time.
    """
    return datetime.now().strftime("%d_%m_%Y_%H_%M_%S")


def take_screenshot(page, file_name):
    os.makedirs("reports/screenshots", exist_ok=True)
    path = os.path.join("reports", "screenshots", f"{file_name}.png")

    page.screenshot(
        path=path,
        full_page=True
    )

    return path


def attach_screenshot_to_allure(path):

    allure.attach.file(
        path,
        name="Screenshot",
        attachment_type=allure.attachment_type.PNG
    )


def switch_to_new_tab(page):
    return page.context.new_page()

def wait_for_page_load(page, timeout=30000):
    """
    Waits for the page to finish loading.

    Parameters:
    page     : Playwright page object.
    timeout  : Maximum wait time in milliseconds (default: 30000 ms).
    """
    page.wait_for_load_state("domcontentloaded", timeout=timeout)

def wait_for_element(page, locator, timeout=10000):
    page.locator(locator).wait_for(
        state="visible",
        timeout=timeout
    )