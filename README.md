# OrangeHRM — Selenium & Pytest Test Automation

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?logo=pytest&logoColor=white)
![Tests](https://img.shields.io/badge/tests-70%20passed-brightgreen)

Automated UI tests for the [OrangeHRM open-source demo](https://opensource-demo.orangehrmlive.com/), an HR management system, built with **Selenium WebDriver**, **Pytest** and the **Page Object Model**. It was my Software Testing course project (6th semester).

**Result:** all **70 tests passed** in the [latest HTML report](docs/report.html), across 6 modules.

![Test report summary](docs/report-summary.png)

## Highlights

- **Page Object Model:** a shared `BasePage` (explicit waits, retry on stale elements) plus one page class per module
- **Pytest fixtures:** `driver` opens a fresh Chrome for every test; `logged_in` and the module fixtures (`admin`, `pim`, …) start each test on the right page
- **Explicit waits everywhere** (`WebDriverWait` + expected conditions), never `time.sleep`
- **Automatic screenshot on failure** through a `pytest_runtest_makereport` hook
- **Markers** to run one module or a smoke subset: `pytest -m smoke`, `pytest -m pim`, …
- **Parametrised tests:** one test checks navigation to four modules
- **Configurable** through environment variables or a `.env` file (URL, credentials, headless mode)
- **HTML reports** with `pytest-html`

## Test coverage

| Module | File | Tests | What is checked |
|---|---|---|---|
| Login | `test_login.py` | 9 | Valid login, invalid username / password, empty fields, password masking, logout |
| Dashboard | `test_dashboard.py` | 8 | Dashboard loads, user menu, sidebar, navigation to PIM / Leave / Recruitment / Admin, widgets |
| Admin | `test_admin.py` | 13 | User list, Add User form fields, empty-form validation, search / reset, role dropdown |
| PIM (employees) | `test_pim.py` | 14 | Employee list, Add Employee form, empty-form validation, search with a non-existent ID, input handling |
| Leave | `test_leave.py` | 13 | Leave list, Apply Leave form (type, from/to dates), empty-form validation, search |
| Recruitment | `test_recruitment.py` | 13 | Candidate list, Add Candidate form fields, empty-form validation, search |
| **Total** | | **70** | Includes **negative tests**: invalid credentials, empty forms and a non-existent employee ID |

Test IDs follow the pattern `TC_<MODULE>_<NN>`, for example `test_TC_LOGIN_02_invalid_username`.

## Project structure

```
orangehrm-selenium-pytest/
├── pages/                 Page objects
│   ├── base_page.py       click / type / wait helpers shared by all pages
│   ├── login_page.py
│   ├── dashboard_page.py
│   ├── admin_page.py
│   ├── pim_page.py
│   ├── leave_page.py
│   └── recruitment_page.py
├── tests/                 Test cases (one file per module)
├── conftest.py            Browser fixture, login fixture, screenshot-on-failure hook
├── config.py              URL, credentials, browser, headless (from env / .env)
├── pytest.ini             Test paths and markers
├── requirements.txt
└── docs/                  Saved HTML report and summary screenshot
```

### Example

```python
# pages/login_page.py
class LoginPage(BasePage):
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".oxd-alert-content-text")

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

# tests/test_login.py
def test_TC_LOGIN_03_invalid_password(driver):
    page = LoginPage(driver)
    page.login(USERNAME, "wrong_password")
    assert page.error_is_displayed()
```

## Run it

Requirements: Python 3.10+ and Google Chrome. Selenium Manager downloads the matching ChromeDriver automatically.

```bash
git clone https://github.com/MARIAM-AMTULLAH/orangehrm-selenium-pytest.git
cd orangehrm-selenium-pytest
python -m venv venv
venv\Scripts\activate            # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt

pytest                                                # all 70 tests
pytest -m smoke                                       # login + dashboard smoke tests
pytest -m pim                                         # one module
pytest --html=reports/report.html --self-contained-html   # with HTML report
```

Run without opening a browser window:

```bash
set HEADLESS=true      # Windows   (macOS/Linux: export HEADLESS=true)
pytest
```

The demo credentials (`Admin` / `admin123`) are published by OrangeHRM on its demo login page. To use another instance, copy `.env.example` to `.env` and change the values.

### Run on GitHub Actions

The workflow in `.github/workflows/tests.yml` runs the suite headless on a clean Ubuntu runner and uploads the HTML report and failure screenshots. Start it from the **Actions** tab → **OrangeHRM UI tests** → **Run workflow**, and optionally enter a marker such as `smoke`.

## What I learned

- Designing a maintainable framework with page objects instead of repeating locators in every test
- Writing stable waits for a slow, JavaScript-heavy app (OrangeHRM is built with Vue)
- Choosing XPath vs CSS locators, for example finding inputs by their label text
- Using Pytest fixtures, markers, parametrisation and hooks

## Future improvements

- End-to-end flows that create and then delete data (add employee → search → delete)
- Data-driven login tests from a CSV file
- Cross-browser runs (Firefox, Edge)

## Author

**Mariam Amtullah** · [GitHub](https://github.com/MARIAM-AMTULLAH) · [LinkedIn](https://www.linkedin.com/in/mariam-amtullah)
