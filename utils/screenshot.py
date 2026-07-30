import os
from datetime import datetime
import allure


class ScreenshotUtil:

    @staticmethod
    def capture_and_attach(page, name):

        os.makedirs(
            "reports/screenshots",
            exist_ok=True
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        file_path = (
            f"reports/screenshots/"
            f"{name}_{timestamp}.png"
        )

        page.screenshot(
            path=file_path,
            full_page=True
        )

        allure.attach.file(
            file_path,
            name=name,
            attachment_type=allure.attachment_type.PNG
        )

        return file_path