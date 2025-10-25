import pytest
import allure
from playwright.sync_api import Page
from pages.footer_page import FooterPage

@pytest.fixture
def footer_page(page: Page) -> FooterPage:
    return FooterPage(page)

@allure.feature("Footer")
@pytest.mark.smoke
class TestFooterPage:

    @allure.story("العناصر الأساسية")
    @allure.title("اختبار العثور على الفوتر")
    @allure.description("التحقق من وجود حاوية الفوتر الرئيسية في الصفحة.")
    def test_find_footer(self, footer_page: FooterPage):
        footer = footer_page.find_footer()
        assert footer is not None, "Footer container not found"

    @allure.story("العناصر الأساسية")
    @allure.title("اختبار ظهور الفوتر")
    @allure.description("التحقق من أن الفوتر ظاهر للمستخدم.")
    def test_is_footer_visible(self, footer_page: FooterPage):
        assert footer_page.is_footer_visible(), "Footer is not visible"

    @allure.story("الروابط")
    @allure.title("اختبار عدد روابط التواصل الاجتماعي")
    @allure.description("التحقق من وجود روابط تواصل اجتماعي في الفوتر.")
    def test_get_social_links_count(self, footer_page: FooterPage):
        social_links_count = footer_page.get_social_links_count()
        assert social_links_count > 0, "No social links found"

    @allure.story("الروابط")
    @allure.title("اختبار عدد روابط الفوتر")
    @allure.description("التحقق من وجود روابط أقسام مختلفة في الفوتر.")
    def test_get_footer_links_count(self, footer_page: FooterPage):
        footer_links_count = footer_page.get_footer_links_count()
        assert footer_links_count > 0, "No footer links found"