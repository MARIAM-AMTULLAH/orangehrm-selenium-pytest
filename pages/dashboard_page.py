from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):

    DASHBOARD_HEADING = (
        By.XPATH,
        "//*[self::h6 or self::h5][contains(.,'Dashboard')]"
    )

    USER_MENU = (
        By.CSS_SELECTOR,
        ".oxd-userdropdown-tab"
    )

    def dashboard_is_visible(self):
        return self.is_visible(self.DASHBOARD_HEADING)

    def open_user_menu(self):
        self.click(self.USER_MENU)

    def logout(self):
        self.open_user_menu()

        self.click((
            By.XPATH,
            "//a[normalize-space()='Logout']"
        ))