"""
Home Page Object - Contains all methods for interacting with the home page.
"""

import allure
from playwright.sync_api import Page, Locator
from typing import Optional

from utils.base_page import BasePage
from locators import Locators

class HomePage(BasePage):
    """
    Methods for home page specific validations.
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.home_locators = Locators.Home

    @allure.step("البحث عن البانر الرئيسي")
    def get_banner(self) -> Optional[Locator]:
        """
        Finds the banner container element on the home page.
        """
        return self.find_element(self.home_locators.HERO_SECTION, "Banner container")

    @allure.step("البحث عن أيقونة البانر")
    def get_banner_icon(self) -> Optional[Locator]:
        """
        Finds the banner icon element on the home page.
        """
        return self.find_element(self.home_locators.BANNER_ICON, "Banner icon")