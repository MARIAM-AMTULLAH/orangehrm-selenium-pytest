
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.leave_page import LeavePage


@pytest.fixture
def leave(logged_in):
    page = LeavePage(logged_in)
    page.open_leave()
    return page


@pytest.mark.leave
def test_TC_LEAVE_01_open_leave_module(leave):
    assert "leave" in leave.driver.current_url.lower()


@pytest.mark.leave
def test_TC_LEAVE_02_leave_page_heading(leave):
    assert "leave" in leave.page_heading().lower()



@pytest.mark.leave
def test_TC_LEAVE_03_leave_page_controls_visible(leave):

    search_button = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    reset_button = (
        By.XPATH,
        "//button[normalize-space()='Reset']"
    )

    assert (
        leave.is_visible(search_button)
        and leave.is_visible(reset_button)
    )

@pytest.mark.leave
def test_TC_LEAVE_04_leave_table_or_form_visible(leave):
    assert (
        leave.leave_table_visible()
        or leave.driver.find_elements(
            By.CSS_SELECTOR, "form"
        )
    )


@pytest.mark.leave
def test_TC_LEAVE_05_open_apply_leave_page(leave):
    leave.open_apply_leave()
    assert "apply" in leave.driver.current_url.lower()


@pytest.mark.leave
def test_TC_LEAVE_06_apply_leave_form_fields_visible(leave):
    leave.open_apply_leave()
    assert leave.apply_form_visible()


@pytest.mark.leave
def test_TC_LEAVE_07_leave_type_dropdown_visible(leave):
    leave.open_apply_leave()
    assert leave.is_visible(leave.LEAVE_TYPE)


@pytest.mark.leave
def test_TC_LEAVE_08_from_date_field_visible(leave):
    leave.open_apply_leave()
    assert leave.is_visible(leave.FROM_DATE)


@pytest.mark.leave
def test_TC_LEAVE_09_to_date_field_visible(leave):
    leave.open_apply_leave()
    assert leave.is_visible(leave.TO_DATE)


@pytest.mark.leave
def test_TC_LEAVE_10_empty_leave_form_validation(leave):

    leave.open_apply_leave()

    apply_button = (
        By.XPATH,
        "//button[normalize-space()='Apply']"
    )

    leave.click(apply_button)

    error_locator = (
        By.CSS_SELECTOR,
        ".oxd-input-field-error-message"
    )

    errors = WebDriverWait(leave.driver, 20).until(
        EC.visibility_of_all_elements_located(error_locator)
    )

    assert len(errors) > 0

@pytest.mark.leave
def test_TC_LEAVE_11_leave_navigation_available(leave):
    assert leave.is_visible(leave.LEAVE_MENU)


@pytest.mark.leave
def test_TC_LEAVE_12_leave_page_url(leave):
    assert "/leave/" in leave.driver.current_url.lower()


@pytest.mark.leave
def test_TC_LEAVE_13_leave_search_empty_criteria(leave):
    leave.open_leave()

    search_button = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    leave.click(search_button)

    assert leave.leave_table_visible()