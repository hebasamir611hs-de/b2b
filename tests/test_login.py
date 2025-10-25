
import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage
from test_data.login_data import get_login_data

@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)

@pytest.mark.smoke
class TestLoginPage:
    def test_successful_login(self, login_page: LoginPage):
        login_page.navigate_to_login_page()
        valid_user = get_login_data("valid_user")
        login_page.perform_login(valid_user["username"], valid_user["password"])
        assert login_page.is_login_successful(), "Login was not successful"
