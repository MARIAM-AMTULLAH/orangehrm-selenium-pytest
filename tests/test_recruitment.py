
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.recruitment_page import RecruitmentPage


@pytest.fixture
def recruitment(logged_in):
    page = RecruitmentPage(logged_in)
    page.open_recruitment()
    return page


@pytest.mark.recruitment
def test_TC_REC_01_open_recruitment_module(recruitment):
    assert "recruitment" in recruitment.driver.current_url.lower()


@pytest.mark.recruitment
def test_TC_REC_02_recruitment_heading_visible(recruitment):
    assert "recruitment" in recruitment.page_heading().lower()


@pytest.mark.recruitment
def test_TC_REC_03_candidate_table_visible(recruitment):
    assert recruitment.candidate_table_visible()


@pytest.mark.recruitment
def test_TC_REC_04_add_candidate_button_visible(recruitment):
    assert recruitment.is_visible(recruitment.ADD_BUTTON)


@pytest.mark.recruitment
def test_TC_REC_05_open_add_candidate_form(recruitment):
    recruitment.open_add_candidate()
    assert recruitment.candidate_form_visible()


@pytest.mark.recruitment
def test_TC_REC_06_first_name_field_visible(recruitment):
    recruitment.open_add_candidate()
    assert recruitment.is_visible(recruitment.FIRST_NAME)


@pytest.mark.recruitment
def test_TC_REC_07_middle_name_field_visible(recruitment):
    recruitment.open_add_candidate()
    assert recruitment.is_visible(recruitment.MIDDLE_NAME)


@pytest.mark.recruitment
def test_TC_REC_08_last_name_field_visible(recruitment):
    recruitment.open_add_candidate()
    assert recruitment.is_visible(recruitment.LAST_NAME)


@pytest.mark.recruitment
def test_TC_REC_09_candidate_email_field_visible(recruitment):
    recruitment.open_add_candidate()
    assert recruitment.is_visible(recruitment.EMAIL)


@pytest.mark.recruitment
def test_TC_REC_10_empty_candidate_form_validation(recruitment):
    recruitment.open_add_candidate()
    recruitment.click(recruitment.SAVE_BUTTON)

    errors = WebDriverWait(recruitment.driver, 20).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, ".oxd-input-field-error-message")
        )
    )

    assert len(errors) > 0


@pytest.mark.recruitment
def test_TC_REC_11_candidate_form_save_button_visible(recruitment):
    recruitment.open_add_candidate()
    assert recruitment.is_visible(recruitment.SAVE_BUTTON)



@pytest.mark.recruitment
def test_TC_REC_12_candidate_search_controls_available(
    recruitment
):

    search_button = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    assert recruitment.is_visible(search_button)


@pytest.mark.recruitment
def test_TC_REC_13_candidate_search_empty_criteria(recruitment):
    recruitment.open_recruitment()

    search_button = (
        By.XPATH,
        "//button[normalize-space()='Search']"
    )

    recruitment.click(search_button)

    assert recruitment.candidate_table_visible()