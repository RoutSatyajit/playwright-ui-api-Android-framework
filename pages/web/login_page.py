from locators.login_locators import LoginLocators


class LoginPage:
    def __init__(self, page):
        self.page = page

    def is_username_visible(self):
        return self.page.locator(LoginLocators.USERNAME).is_visible()

    def is_password_visible(self):
        return self.page.locator(LoginLocators.PASSWORD).is_visible()

    def is_otp_visible(self):
        return self.page.locator(LoginLocators.GET_OTP).is_visible()

    def enter_mobile_number(self, mobile_number):
        if not mobile_number.isdigit():
            raise ValueError("Mobile number must contain digits only.")
        self.page.locator(LoginLocators.MOBILE_NUMBER).fill(mobile_number)

    def enter_username(self, username):
        self.enter_mobile_number(username)

    def enter_password(self, password):
        self.page.locator(LoginLocators.PASSWORD).fill(password)

    def click_get_otp(self):
        self.page.locator(LoginLocators.GET_OTP).click()
    
    def enter_otp(self, otp):
        self.page.locator(LoginLocators.OTP_BOXES).first.wait_for(state="visible")
        otp_inputs = self.page.locator(LoginLocators.OTP_BOXES)
        if otp_inputs.count() < len(otp):
            raise ValueError("The page does not contain enough OTP input fields.")

        for i, digit in enumerate(otp):
            otp_inputs.nth(i).fill(digit)

    def submit_otp(self, otp):
        self.enter_otp(otp)
        self.click_login()

    def click_login(self):
        self.page.locator(LoginLocators.LOGIN_BUTTON).click()

    def click_resend_otp(self):
        self.page.locator(LoginLocators.RESEND_OTP).click()

    def click_change_number(self):
        self.page.locator(LoginLocators.CHANGE_NUMBER).click()

    def is_login_button_visible(self):
        return self.page.locator(LoginLocators.LOGIN_BUTTON).is_visible()

    def is_resend_otp_visible(self):
        return self.page.locator(LoginLocators.RESEND_OTP).is_visible()

    def is_otp_boxes_visible(self):
        return self.page.locator(LoginLocators.OTP_BOXES).first.is_visible()