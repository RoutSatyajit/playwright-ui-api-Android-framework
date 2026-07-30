import allure
import pytest

from pages.web.login_page import LoginPage
from pages.web.otp_page import OtpPage
from pages.web.dashboard_page import HomePage

from locators.login_locators import LoginLocators
from locators.dashboard_locators import DashboardLocators

from utils.logger import get_logger
from utils.config import BASE_URL, OTP_URL
from resources.test_data import MOBILE_NUMBER, PASSWORD

from utils.screenshot import ScreenshotUtil

from utils.helper import (
    wait_for_page_load,
    wait_for_element,
)


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.regression
@allure.title("Verify Login Functionality")
def test_login(page):

    logger = get_logger(__name__)

    if not MOBILE_NUMBER or not PASSWORD:
        pytest.fail(
            "TEST_MOBILE_NUMBER and TEST_PASSWORD must be configured "
            "as environment or CI secret variables."
        )

    login_page = LoginPage(page)
    home_page = HomePage(page)

    # -------------------------------------------------
    # Navigate to Login Page
    # -------------------------------------------------

    with allure.step("Navigate to Login Page"):

        logger.info(f"Launching URL : {BASE_URL}")

        page.goto(BASE_URL)

        wait_for_page_load(page)

        assert login_page.is_username_visible(), \
            "Mobile Number field is not visible."

        logger.info("Login page loaded successfully")

    # -------------------------------------------------
    # Enter Credentials
    # -------------------------------------------------

    with allure.step("Enter Mobile Number and Password"):

        logger.info("Entering mobile number")
        login_page.enter_mobile_number(MOBILE_NUMBER)

        logger.info("Entering password")
        login_page.enter_password(PASSWORD)

    # -------------------------------------------------
    # Click Get OTP
    # -------------------------------------------------

    with allure.step("Click Get OTP Button"):

        wait_for_element(
            page,
            LoginLocators.GET_OTP
        )

        logger.info("Clicking Get OTP button")

        login_page.click_get_otp()

    # -------------------------------------------------
    # Fetch OTP
    # -------------------------------------------------

    with allure.step("Fetch OTP From OTP Service"):

        otp_tab = page.context.new_page()

        try:

            logger.info(
                f"Opening OTP URL : {OTP_URL}"
            )

            otp_tab.goto(OTP_URL)

            wait_for_page_load(otp_tab)

            otp_tab.reload()

            wait_for_page_load(otp_tab)

            otp_page = OtpPage(otp_tab)

            otp = otp_page.get_otp(MOBILE_NUMBER)

            assert otp, \
                "OTP is not fetched successfully."

            logger.info(
                f"OTP fetched successfully : {otp}"
            )

        finally:

            otp_tab.close()

    # -------------------------------------------------
    # Submit OTP
    # -------------------------------------------------

    with allure.step("Submit OTP"):

        logger.info("Submitting OTP")

        login_page.submit_otp(otp)

    # -------------------------------------------------
    # Wait For Home Page
    # -------------------------------------------------

    with allure.step("Wait For Dashboard Page"):

        wait_for_page_load(page)

    # -------------------------------------------------
    # Verify Dashboard Elements
    # -------------------------------------------------

    with allure.step("Verify Dashboard Elements"):

        wait_for_element(
            page,
            DashboardLocators.PAY_PORTAL
        )

        wait_for_element(
            page,
            DashboardLocators.BI_DASHBOARD
        )

        wait_for_element(
            page,
            DashboardLocators.PROFILE
        )

        assert home_page.is_pay_portal_visible(), \
            "Pay Portal is not visible."

        assert home_page.is_bi_dashboard_visible(), \
            "BI Dashboard is not visible."

        assert home_page.is_profile_visible(), \
            "Profile is not visible."

        logger.info(
            "Dashboard validation successful"
        )

    # -------------------------------------------------
    # Capture Dashboard Screenshot
    # -------------------------------------------------

    with allure.step("Capture Login Success Screenshot"):

        ScreenshotUtil.capture_and_attach(
            page,
            "login_success"
        )

        logger.info(
            "Login success screenshot captured"
        )

    # -------------------------------------------------
    # Verify Login Success
    # -------------------------------------------------

    with allure.step("Verify Successful Login"):

        logger.info(
            f"Current URL : {page.url}"
        )

        assert "login" not in page.url.lower(), \
            f"Login failed. Current URL : {page.url}"

        logger.info(
            "Login successful"
        )

    # -------------------------------------------------
    # Open Profile Menu
    # -------------------------------------------------

    with allure.step("Open Profile Menu"):

        wait_for_element(
            page,
            DashboardLocators.PROFILE
        )

        logger.info(
            "Opening profile menu"
        )

        home_page.click_profile()

        wait_for_element(
            page,
            DashboardLocators.LOGOUT
        )

        assert home_page.is_logout_visible(), \
            "Logout option is not visible."

        logger.info(
            "Logout option displayed"
        )

    # -------------------------------------------------
    # Capture Profile Screenshot
    # -------------------------------------------------

    with allure.step("Capture Profile Menu Screenshot"):

        ScreenshotUtil.capture_and_attach(
            page,
            "profile_menu"
        )

        logger.info(
            "Profile screenshot captured"
        )

    # -------------------------------------------------
    # Logout
    # -------------------------------------------------

    with allure.step("Logout From Application"):

        logger.info(
            "Clicking logout"
        )

        home_page.click_logout()

        wait_for_page_load(page)

        wait_for_element(
            page,
            LoginLocators.USERNAME
        )

        assert login_page.is_username_visible(), \
            "User is not redirected to Login Page."

        logger.info(
            "Logout successful"
        )

    # -------------------------------------------------
    # Attach Execution Logs
    # -------------------------------------------------

    with allure.step("Attach Execution Logs"):

        try:

            allure.attach.file(
                "logs/automation.log",
                name="Execution Logs",
                attachment_type=allure.attachment_type.TEXT
            )

            logger.info(
                "Execution logs attached"
            )

        except Exception as e:

            logger.warning(
                f"Unable to attach logs : {e}"
            )
