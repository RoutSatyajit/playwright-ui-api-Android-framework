from locators.dashboard_locators import DashboardLocators


class HomePage:
    def __init__(self, page):
        self.page = page

    # ---------------------------------
    # Change Number
    # ---------------------------------

    def click_change_number(self):
        self.page.locator(DashboardLocators.CHANGE_NAME).click()

    def is_change_number_visible(self):
        return self.page.locator(DashboardLocators.CHANGE_NAME).is_visible()


    # ---------------------------------
    # BI Dashboard
    # ---------------------------------

    def click_bi_dashboard(self):
        self.page.locator(DashboardLocators.BI_DASHBOARD).click()
    
    def get_bi_dashboard_text(self):
        return self.page.locator(DashboardLocators.BI_DASHBOARD).text_content()

    def is_bi_dashboard_visible(self):
        return self.page.locator(DashboardLocators.BI_DASHBOARD).is_visible()


    # ---------------------------------
    # Pay Portal
    # ---------------------------------

    def click_pay_portal(self):
        self.page.locator(DashboardLocators.PAY_PORTAL).click()

    def is_pay_portal_visible(self):
        return self.page.locator(DashboardLocators.PAY_PORTAL).is_visible()


    # ---------------------------------
    # Profile
    # ---------------------------------

    def is_profile_visible(self):
        return self.page.locator(DashboardLocators.PROFILE).is_visible()
    
    def click_profile(self):
        self.page.locator(DashboardLocators.PROFILE).click()
        
    def get_profile_name(self):
        return self.page.locator(DashboardLocators.PROFILE).text_content()


    # ---------------------------------
    # Logout
    # ---------------------------------

    def click_logout(self):
        self.page.locator(DashboardLocators.LOGOUT).click()

    def is_logout_visible(self):
        return self.page.locator(DashboardLocators.LOGOUT).is_visible()
   
   
   
   
