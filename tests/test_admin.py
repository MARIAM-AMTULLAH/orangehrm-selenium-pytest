
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.admin_page import AdminPage


@pytest.fixture
def admin(logged_in):
    page = AdminPage(logged_in)
    page.open_admin()
    return page


@pytest.mark.admin
def test_TC_ADMIN_01_open_admin_module(admin):
    assert "admin" in admin.driver.current_url.lower()


@pytest.mark.admin
def test_TC_ADMIN_02_admin_heading_visible(admin):
    assert "admin" in admin.page_heading().lower()


@pytest.mark.admin
def test_TC_ADMIN_03_user_table_visible(admin):
    assert admin.user_table_visible()


@pytest.mark.admin
def test_TC_ADMIN_04_add_user_button_visible(admin):
    assert admin.is_visible(admin.ADD_BUTTON)


@pytest.mark.admin
def test_TC_ADMIN_05_open_add_user_form(admin):
    admin.open_add_user()
    assert admin.user_form_visible()


@pytest.mark.admin
def test_TC_ADMIN_06_username_field_visible(admin):
    admin.open_add_user()
    assert admin.is_visible(admin.USERNAME)


@pytest.mark.admin
def test_TC_ADMIN_07_password_field_visible(admin):
    admin.open_add_user()
    assert admin.is_visible(admin.PASSWORD)


@pytest.mark.admin
def test_TC_ADMIN_08_confirm_password_field_visible(admin):
    admin.open_add_user()
    assert admin.is_visible(admin.CONFIRM_PASSWORD)


@pytest.mark.admin
def test_TC_ADMIN_09_search_and_reset_buttons_visible(admin):
    assert admin.search_controls_visible()


@pytest.mark.admin
def test_TC_ADMIN_10_empty_user_form_validation(admin):
    admin.open_add_user()
    admin.click(admin.SAVE_BUTTON)

    errors = WebDriverWait(admin.driver, 20).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, ".oxd-input-field-error-message")
        )
    )

    assert len(errors) > 0



@pytest.mark.admin
def test_TC_ADMIN_11_user_search_fields_available(admin):

    username_label = (
        By.XPATH,
        "//label[normalize-space()='Username']"
    )

    assert admin.is_visible(username_label)



@pytest.mark.admin
def test_TC_ADMIN_12_reset_user_search(admin):
    admin.click(admin.RESET_BUTTON)
    assert admin.is_visible(admin.SEARCH_BUTTON)


@pytest.mark.admin
def test_TC_ADMIN_13_user_role_dropdown_visible(admin):
    role_dropdown = (
        By.XPATH,
        "//label[normalize-space()='User Role']/following::div[contains(@class,'oxd-select-text')][1]"
    )

    assert admin.is_visible(role_dropdown)