
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LeavePage(BasePage):

    LEAVE_MENU = (
        By.XPATH,
        "//a[.//span[normalize-space()='Leave']]"
    )

    APPLY_LINK = (
        By.XPATH,
        "//*[self::a or self::span][normalize-space()='Apply']"
    )

    LEAVE_TYPE = (
        By.XPATH,
        "//label[normalize-space()='Leave Type']/following::div[contains(@class,'oxd-select-text')][1]"
    )

    FROM_DATE = (
        By.XPATH,
        "//label[normalize-space()='From Date']/following::input[1]"
    )

    TO_DATE = (
        By.XPATH,
        "//label[normalize-space()='To Date']/following::input[1]"
    )

    APPLY_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Apply']"
    )

    def open_leave(self):
        self.click(self.LEAVE_MENU)

    def open_apply_leave(self):
        self.open_leave()
        self.click(self.APPLY_LINK)

    def apply_form_visible(self):
        return (
            self.is_visible(self.LEAVE_TYPE)
            and self.is_visible(self.FROM_DATE)
            and self.is_visible(self.TO_DATE)
        )

    def leave_table_visible(self):
        return self.is_visible(
            (By.CSS_SELECTOR, ".oxd-table")
        )

    def visible_inputs(self):
        return [
            element for element in
            self.driver.find_elements(
                By.CSS_SELECTOR, "input.oxd-input"
            )
            if element.is_displayed()
        ]
