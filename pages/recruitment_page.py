
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RecruitmentPage(BasePage):

    RECRUITMENT_MENU = (
        By.XPATH,
        "//a[.//span[normalize-space()='Recruitment']]"
    )

    ADD_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Add']"
    )

    FIRST_NAME = (
        By.XPATH,
        "//input[@placeholder='First Name']"
    )

    MIDDLE_NAME = (
        By.XPATH,
        "//input[@placeholder='Middle Name']"
    )

    LAST_NAME = (
        By.XPATH,
        "//input[@placeholder='Last Name']"
    )

    EMAIL = (
        By.XPATH,
        "//label[normalize-space()='Email']/following::input[1]"
    )

    SAVE_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Save']"
    )

    SEARCH_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    def open_recruitment(self):
        self.click(self.RECRUITMENT_MENU)

    def open_add_candidate(self):
        self.click(self.ADD_BUTTON)

    def candidate_form_visible(self):
        return (
            self.is_visible(self.FIRST_NAME)
            and self.is_visible(self.LAST_NAME)
        )

    def candidate_table_visible(self):
        return self.is_visible(
            (By.CSS_SELECTOR, ".oxd-table")
        )

    def enter_candidate_name(self, first, middle, last):
        self.enter_text(self.FIRST_NAME, first)
        self.enter_text(self.MIDDLE_NAME, middle)
        self.enter_text(self.LAST_NAME, last)
