import pytest
import allure
from playwright.sync_api import Page
from pages.home_page import HomePage

@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)

@allure.feature("Home Page")
@pytest.mark.smoke
class TestHomePage:

    @allure.story("العناصر الأساسية")
    @allure.title("اختبار العثور على البانر الرئيسي")
    @allure.description("التحقق من وجود البانر الرئيسي في الصفحة الرئيسية.")
    def test_get_banner(self, home_page: HomePage):
        banner = home_page.get_banner()
        assert banner is not None, "Banner container not found"

    @allure.story("العناصر الأساسية")
    @allure.title("اختبار العثور على أيقونة البانر")
    @allure.description("التحقق من وجود أيقونة داخل البانر الرئيسي.")
    def test_get_banner_icon(self, home_page: HomePage):
        banner_icon = home_page.get_banner_icon()
        assert banner_icon is not None, "Banner icon not found"