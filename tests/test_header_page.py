import pytest
import allure
from playwright.sync_api import Page
from pages.header_page import HeaderPage

@pytest.fixture
def header_page(page: Page) -> HeaderPage:
    return HeaderPage(page)

@allure.feature("Header")
@pytest.mark.smoke
class TestHeaderPage:

    @allure.story("العناصر الأساسية")
    @allure.title("اختبار العثور على الهيدر")
    @allure.description("التحقق من وجود حاوية الهيدر الرئيسية في الصفحة.")
    def test_find_header(self, header_page: HeaderPage):
        header = header_page.find_header()
        assert header is not None, "Header container not found"

    @allure.story("العناصر الأساسية")
    @allure.title("اختبار العثور على الشعار")
    @allure.description("التحقق من وجود الشعار في الهيدر.")
    def test_find_logo(self, header_page: HeaderPage):
        logo = header_page.find_logo()
        assert logo is not None, "Logo not found"

    @allure.story("التنقل")
    @allure.title("اختبار العثور على زر تسجيل الدخول")
    @allure.description("التحقق من وجود زر تسجيل الدخول للمستخدمين الضيوف.")
    def test_find_login_button(self, header_page: HeaderPage):
        login_button = header_page.find_login_button()
        assert login_button is not None, "Login button not found"

    @allure.story("الوظائف")
    @allure.title("اختبار العثور على زر تغيير اللغة")
    @allure.description("التحقق من وجود أيقونة تغيير اللغة.")
    def test_find_language_switcher(self, header_page: HeaderPage):
        lang_switcher = header_page.find_language_switcher()
        assert lang_switcher is not None, "Language switcher not found"