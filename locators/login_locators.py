class LoginLocators:
    MOBILE_NUMBER = "input.Login-floating-input[type='text'][maxlength='10']"
    PASSWORD = "input.Login-floating-input[type='password']"
    USERNAME = MOBILE_NUMBER
    GET_OTP = "//button[text()='Get OTP']"
    OTP_BOXES = "//input[contains(@class,'otp-box')]"
    RESEND_OTP = "//p[text()='Resend OTP']"
    LOGIN_BUTTON = "//button[text()='Login']"
    CHANGE_NUMBER = "text='Change Number'"