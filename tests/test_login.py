import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

from config import USERNAME, PASSWORD


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_01_valid_login(driver):

    page = LoginPage(driver)
    page.login(USERNAME, PASSWORD)

    dashboard = DashboardPage(driver)

    assert dashboard.dashboard_is_visible()


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_02_invalid_username(driver):

    page = LoginPage(driver)

    page.login("wrong_user", PASSWORD)

    assert page.error_is_displayed()


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_03_invalid_password(driver):

    page = LoginPage(driver)

    page.login(USERNAME, "wrong_password")

    assert page.error_is_displayed()


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_04_empty_fields(driver):

    page = LoginPage(driver)
    page.click_login()

    errors = WebDriverWait(driver, 20).until(
        EC.visibility_of_all_elements_located(
            (By.CSS_SELECTOR, ".oxd-input-field-error-message")
        )
    )

    assert len(errors) > 0


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_05_empty_username(driver):

    page = LoginPage(driver)

    page.enter_password(PASSWORD)
    page.click_login()

    assert page.is_visible(
        (By.CSS_SELECTOR, ".oxd-input-field-error-message")
    )


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_06_empty_password(driver):

    page = LoginPage(driver)

    page.enter_username(USERNAME)
    page.click_login()

    assert page.is_visible(
        (By.CSS_SELECTOR, ".oxd-input-field-error-message")
    )


@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_07_password_masking(driver):

    password = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "input[type='password']")
        )
    )

    assert password.get_attribute("type") == "password"



@pytest.mark.login
@pytest.mark.smoke
def test_TC_LOGIN_08_logout(logged_in):

    dashboard = DashboardPage(logged_in)
    dashboard.logout()

    assert "login" in logged_in.current_url.lower()


@pytest.mark.login
def test_TC_LOGIN_09_username_field_accepts_text(driver):
    
    username_locator = (By.NAME, "username")

    username = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(username_locator)
    )

    username.clear()
    username.send_keys("Admin")

    assert username.get_attribute("value") == "Admin"