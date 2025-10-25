"""
Header Page Object - Handles all header-related validations and interactions.
"""

import time
import allure
from typing import Optional
from playwright.sync_api import Page, Locator

from utils.base_page import BasePage
from locators import Locators
from config.config import Settings

class HeaderPage(BasePage):
    """
    Header Page Object for validating and interacting with header elements.
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.header_locators = Locators.Header
        self.common_locators = Locators.Common

    @allure.step("البحث عن الهيدر")
    def find_header(self) -> Optional[Locator]:
        return self.find_element(self.common_locators.HEADER, "Header container")

    @allure.step("البحث عن الشعار")
    def find_logo(self) -> Optional[Locator]:
        return self.find_element(self.header_locators.LOGO, "Logo")

    @allure.step("البحث عن زر تسجيل الدخول")
    def find_login_button(self) -> Optional[Locator]:
        return self.find_element(self.header_locators.LOGIN_LINK, "Login button")

    @allure.step("البحث عن زر تغيير اللغة")
    def find_language_switcher(self) -> Optional[Locator]:
        return self.find_element(self.header_locators.LANGUAGE_CHANGE_ICON, "Language switcher")

    @allure.step("البحث عن مربع البحث")
    def find_search_box(self) -> Optional[Locator]:
        return self.find_element(self.header_locators.SEARCH_INPUT, "Search box")

    @allure.step("البحث عن أيقونة البحث")
    def find_search_icon(self) -> Optional[Locator]:
        return self.find_element(self.header_locators.SEARCH_ICON, "Search icon")

    @allure.step("التحقق من ظهور الهيدر")
    def is_header_visible(self) -> bool:
        header = self.find_header()
        return header.is_visible() if header else False

    @allure.step("إجراء بحث عن: {search_term}")
    def perform_search(self, search_term: str) -> bool:
        self.logger.info(f"--- Performing search for '{search_term}' ---")
        search_icon = self.find_search_icon()
        if not search_icon:
            self.logger.error("Search icon not found.")
            return False

        self.click(self.header_locators.SEARCH_ICON)
        time.sleep(1) # consider using explicit waits instead

        search_box = self.find_search_box()
        if not search_box:
            self.page.evaluate(f"document.querySelector('{self.header_locators.SEARCH_INPUT}').style.display = 'block';")
            search_box = self.find_search_box()
            if not search_box:
                self.logger.error("Search box not found after making it visible with JavaScript.")
                return False

        self.fill(self.header_locators.SEARCH_INPUT, search_term)
        self.page.press('body', 'Enter')

        try:
            self.page.wait_for_selector(self.common_locators.SEARCH_RESULTS_CONTAINER[0], timeout=10000)
            self.logger.info("✓ Search results dropdown appeared.")
            return True
        except Exception as e:
            self.logger.error(f"✗ Search results did not appear after searching for '{search_term}'. {e}")
            return False

    @allure.step("تغيير اللغة إلى: {target_lang}")
    def switch_language_and_verify(self, target_lang: str) -> bool:
        self.logger.info(f"--- Switching language to '{target_lang.upper()}' ---")
        lang_switcher = self.find_language_switcher()
        if not lang_switcher:
            self.logger.error("Language switcher not found.")
            return False

        self.click(self.header_locators.LANGUAGE_CHANGE_ICON)
        self.page.wait_for_load_state(Settings.WAIT_UNTIL, timeout=Settings.NAVIGATION_TIMEOUT)
        self.logger.info(f"Clicked language switcher. Verifying UI update...")

        try:
            self.page.wait_for_selector(f"html[lang*='{target_lang}']", timeout=5000)
            html_element = self.page.locator("html")
            actual_lang = html_element.get_attribute("lang")
            self.logger.info(f"Found <html lang='{actual_lang}'>")
            
            if target_lang in actual_lang.lower():
                self.logger.info(f"✓ UI updated to {target_lang.upper()} successfully.")
                return True
            else:
                self.logger.error(f"✗ Verification failed. Expected lang='{target_lang}', but found '{actual_lang}'.")
                return False
        except Exception as e:
            self.logger.error(f"✗ Could not verify language change by checking <html lang>: {str(e)}")
            return False
