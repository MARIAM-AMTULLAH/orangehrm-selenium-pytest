
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminPage(BasePage):

    ADMIN_MENU = (
        By.XPATH,
        "//a[.//span[normalize-space()='Admin']]"
    )

    ADD_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Add']"
    )

    USERNAME = (
        By.XPATH,
        "//label[normalize-space()='Username']/following::input[1]"
    )

    PASSWORD = (
        By.XPATH,
        "//label[normalize-space()='Password']/following::input[1]"
    )

    CONFIRM_PASSWORD = (
        By.XPATH,
        "//label[normalize-space()='Confirm Password']/following::input[1]"
    )

    SEARCH_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    RESET_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Reset']"
    )

    SAVE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Save']"
    )

    def open_admin(self):
        self.click(self.ADMIN_MENU)

    def open_add_user(self):
        self.click(self.ADD_BUTTON)

    def user_form_visible(self):
        return (
            self.is_visible(self.USERNAME)
            and self.is_visible(self.PASSWORD)
            and self.is_visible(self.CONFIRM_PASSWORD)
        )

    def user_table_visible(self):
        return self.is_visible(
            (By.CSS_SELECTOR, ".oxd-table")
        )

    def search_controls_visible(self):
        return (
            self.is_visible(self.SEARCH_BUTTON)
            and self.is_visible(self.RESET_BUTTON)
        )
