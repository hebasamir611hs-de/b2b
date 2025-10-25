"""
Footer Page Object - Handles all footer-related validations and interactions.
"""

import allure
from typing import Optional
from playwright.sync_api import Page, Locator

from utils.base_page import BasePage
from locators import Locators

class FooterPage(BasePage):
    """
    Footer Page Object for validating and interacting with footer elements.
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.footer_locators = Locators.Footer

    @allure.step("البحث عن الفوتر")
    def find_footer(self) -> Optional[Locator]:
        return self.find_element(self.footer_locators.FOOTER_CONTENT, "Footer container")

    @allure.step("التحقق من ظهور الفوتر")
    def is_footer_visible(self) -> bool:
        footer = self.find_footer()
        return footer.is_visible() if footer else False

    @allure.step("الحصول على عدد روابط التواصل الاجتماعي")
    def get_social_links_count(self) -> int:
        footer = self.find_footer()
        if footer:
            social_links = self.get_all_elements(self.footer_locators.SOCIAL_LINKS, base_element=footer)
            return len(social_links)
        return 0

    @allure.step("الحصول على عدد روابط الفوتر")
    def get_footer_links_count(self) -> int:
        footer = self.find_footer()
        if footer:
            footer_links = self.get_all_elements(self.footer_locators.FOOTER_LINKS, base_element=footer)
            return len(footer_links)
        return 0