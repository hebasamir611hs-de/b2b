"""
Base Page Class - الكلاس الأساسي لجميع الصفحات
يحتوي على الدوال المشتركة والمفيدة لجميع الصفحات
"""

import logging
import time
import allure
from typing import Optional, List
from playwright.sync_api import Page, Locator, expect
from config.config import Config

class BasePage:
    """الكلاس الأساسي لجميع الصفحات"""

    def __init__(self, page: Page):
        self.page = page
        self.config = Config()
        self.logger = logging.getLogger(self.__class__.__name__)
        self.implicit_wait = self.config.TEST_CONFIG["implicit_wait"]
        self.explicit_wait = self.config.TEST_CONFIG["explicit_wait"]
        self.page_load_timeout = self.config.TEST_CONFIG["page_load_timeout"]

    @allure.step("الانتقال إلى: {url}")
    def navigate_to(self, url: str) -> None:
        try:
            self.logger.info(f"الانتقال إلى: {url}")
            self.page.goto(url, timeout=self.page_load_timeout * 1000)
            self.wait_for_page_load()
            self.logger.info("تم الانتقال بنجاح")
        except Exception as e:
            self.logger.error(f"خطأ في الانتقال إلى {url}: {str(e)}")
            self.take_screenshot_and_attach("navigation_error")
            raise

    def wait_for_page_load(self) -> None:
        try:
            self.page.wait_for_load_state("networkidle", timeout=self.page_load_timeout * 1000)
        except Exception as e:
            self.logger.warning(f"لم يتم تحميل الصفحة بالكامل: {str(e)}")

    def get_element(self, selector: str) -> Locator:
        return self.page.locator(selector)

    @allure.step("النقر على: {selector}")
    def click(self, selector: str, timeout: Optional[int] = None) -> None:
        try:
            timeout = timeout or self.explicit_wait * 1000
            self.get_element(selector).click(timeout=timeout)
            self.logger.info(f"تم النقر على العنصر: {selector}")
        except Exception as e:
            self.logger.error(f"خطأ في النقر على العنصر {selector}: {str(e)}")
            self.take_screenshot_and_attach("click_error")
            raise

    @allure.step("ملء الحقل '{selector}' بالنص: '{text}'")
    def fill(self, selector: str, text: str, timeout: Optional[int] = None) -> None:
        try:
            timeout = timeout or self.explicit_wait * 1000
            element = self.get_element(selector)
            element.clear()
            element.fill(text)
            self.logger.info(f"تم ملء الحقل {selector} بالنص: {text}")
        except Exception as e:
            self.logger.error(f"خطأ في ملء الحقل {selector}: {str(e)}")
            self.take_screenshot_and_attach("fill_error")
            raise

    def take_screenshot_and_attach(self, name: str):
        screenshot_bytes = self.page.screenshot()
        allure.attach(screenshot_bytes, name=f"{name}.png", attachment_type=allure.attachment_type.PNG)

    @allure.step("البحث عن العنصر: {element_name}")
    def find_element(self, selector: str, element_name: str = "") -> Optional[Locator]:
        try:
            element = self.get_element(selector)
            if element.count() > 0:
                self.logger.info(f"تم العثور على العنصر: {element_name or selector}")
                return element
            self.logger.warning(f"العنصر غير موجود: {element_name or selector}")
            return None
        except Exception as e:
            self.logger.error(f"خطأ في العثور على العنصر {element_name or selector}: {str(e)}")
            self.take_screenshot_and_attach("find_element_error")
            return None