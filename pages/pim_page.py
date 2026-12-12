
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class PIMPage(BasePage):

    PIM_MENU = (
        By.XPATH,
        "//a[.//span[normalize-space()='PIM']]"
    )

    ADD_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Add']"
    )

    FIRST_NAME = (By.NAME, "firstName")
    LAST_NAME = (By.NAME, "lastName")
    EMPLOYEE_ID = (
        By.XPATH,
        "//label[normalize-space()='Employee Id']/following::input[1]"
    )

    SEARCH_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    RESET_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Reset']"
    )

    def open_pim(self):
        self.click(self.PIM_MENU)

    def open_add_employee(self):
        self.click(self.ADD_BUTTON)

    def enter_employee_details(self, first, last):
        self.enter_text(self.FIRST_NAME, first)
        self.enter_text(self.LAST_NAME, last)

    def search_employee(self, employee_id):
        self.enter_text(self.EMPLOYEE_ID, employee_id)
        self.click(self.SEARCH_BUTTON)

    def employee_form_visible(self):
        return (
            self.is_visible(self.FIRST_NAME)
            and self.is_visible(self.LAST_NAME)
        )

    def employee_table_visible(self):
        return self.is_visible(
            (By.CSS_SELECTOR, ".oxd-table")
        )
