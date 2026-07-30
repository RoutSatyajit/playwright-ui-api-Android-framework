import json
from datetime import datetime


class OtpPage:

    OTP_FETCH = "//pre"

    def __init__(self, page):
        self.page = page

    def get_otp(self, mobile_number):

        self.page.locator(self.OTP_FETCH).wait_for(
            state="visible",
            timeout=30000
        )

        response_text = (
            self.page.locator(self.OTP_FETCH)
            .text_content() or ""
        )

        response_json = json.loads(response_text)

        otp_records = response_json["data"]["lastTenOtp"]

        matching_records = [
            otp
            for otp in otp_records
            if otp.get("mobileNumber") == str(mobile_number)
        ]

        if not matching_records:
            raise ValueError(
                f"No OTP found for mobile number {mobile_number}"
            )

        latest_otp_record = max(
            matching_records,
            key=lambda x: datetime.fromisoformat(
                x["createdAt"]
            )
        )

        return latest_otp_record["otp"]