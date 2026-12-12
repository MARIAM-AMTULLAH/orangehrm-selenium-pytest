
import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.dashboard_page import DashboardPage


@pytest.mark.smoke
def test_TC_DASH_01_dashboard_loads(logged_in):

    page = DashboardPage(logged_in)

    assert page.dashboard_is_visible()


@pytest.mark.smoke
def test_TC_DASH_02_user_menu_visible(logged_in):

    page = DashboardPage(logged_in)

    assert page.is_visible(page.USER_MENU)


@pytest.mark.smoke
def test_TC_DASH_03_sidebar_visible(logged_in):

    sidebar = WebDriverWait(logged_in, 20).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, ".oxd-sidepanel-body")
        )
    )

    assert sidebar.is_displayed()


@pytest.mark.smoke
@pytest.mark.parametrize(
    "module",
    ["PIM", "Leave", "Recruitment", "Admin"]
)
def test_TC_DASH_04_module_navigation_available(
    logged_in, module
):

    locator = (
        By.XPATH,
        f"//span[contains(@class,'oxd-main-menu-item--name') "
        f"and normalize-space()='{module}']"
    )

    element = WebDriverWait(logged_in, 20).until(
        EC.visibility_of_element_located(locator)
    )

    assert element.is_displayed()

@pytest.mark.smoke
def test_TC_DASH_05_dashboard_widgets_visible(logged_in):

    widget_locator = (
        By.CSS_SELECTOR,
        ".orangehrm-dashboard-widget"
    )

    widgets = WebDriverWait(logged_in, 20).until(
        EC.visibility_of_any_elements_located(widget_locator)
    )

    assert len(widgets) > 0