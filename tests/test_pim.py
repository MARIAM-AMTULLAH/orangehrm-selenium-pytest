
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.pim_page import PIMPage


@pytest.fixture
def pim(logged_in):
    page = PIMPage(logged_in)
    page.open_pim()
    return page


@pytest.mark.pim
def test_TC_PIM_01_open_pim_module(pim):
    assert "pim" in pim.driver.current_url.lower()


@pytest.mark.pim
def test_TC_PIM_02_employee_list_visible(pim):
    assert pim.employee_table_visible()


@pytest.mark.pim
def test_TC_PIM_03_add_employee_button_visible(pim):
    assert pim.is_visible(pim.ADD_BUTTON)


@pytest.mark.pim
def test_TC_PIM_04_open_add_employee_form(pim):
    pim.open_add_employee()
    assert pim.employee_form_visible()


@pytest.mark.pim
def test_TC_PIM_05_first_name_field_visible(pim):
    pim.open_add_employee()
    assert pim.is_visible(pim.FIRST_NAME)


@pytest.mark.pim
def test_TC_PIM_06_last_name_field_visible(pim):
    pim.open_add_employee()
    assert pim.is_visible(pim.LAST_NAME)


@pytest.mark.pim
def test_TC_PIM_07_employee_id_field_visible(pim):
    pim.open_add_employee()
    assert pim.is_visible(pim.EMPLOYEE_ID)


@pytest.mark.pim
def test_TC_PIM_08_employee_search_controls_visible(pim):
    assert pim.is_visible(pim.SEARCH_BUTTON)
    assert pim.is_visible(pim.RESET_BUTTON)


@pytest.mark.pim
def test_TC_PIM_09_search_with_nonexistent_id(pim):
    pim.search_employee("99999999")

    # Search should complete and show either an empty state or table.
    assert (
        pim.is_visible(
            (By.XPATH, "//*[contains(.,'No Records Found')]")
        )
        or pim.employee_table_visible()
    )


@pytest.mark.pim
def test_TC_PIM_10_add_employee_empty_form_validation(pim):

    pim.open_add_employee()

    save_button = (
        By.XPATH,
        "//button[normalize-space()='Save']"
    )

    pim.click(save_button)

    error_locator = (
        By.CSS_SELECTOR,
        ".oxd-input-field-error-message"
    )

    errors = WebDriverWait(pim.driver, 20).until(
        EC.visibility_of_all_elements_located(error_locator)
    )

    assert len(errors) > 0


@pytest.mark.pim
def test_TC_PIM_11_reset_search(pim):
    pim.click(pim.RESET_BUTTON)
    assert pim.is_visible(pim.SEARCH_BUTTON)


@pytest.mark.pim
def test_TC_PIM_12_employee_page_heading(pim):
    heading = pim.page_heading().lower()
    assert "employee" in heading or "pim" in heading


@pytest.mark.pim
def test_TC_PIM_13_employee_search_empty_criteria(pim):
    pim.open_pim()

    search_button = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    pim.click(search_button)

    assert pim.employee_table_visible()


@pytest.mark.pim
def test_TC_PIM_14_employee_name_fields_accept_text(pim):
    pim.open_add_employee()

    pim.enter_employee_details("Test", "Employee")

    first_name = pim.driver.find_element(By.NAME, "firstName")
    last_name = pim.driver.find_element(By.NAME, "lastName")

    assert first_name.get_attribute("value") == "Test"
    assert last_name.get_attribute("value") == "Employee"