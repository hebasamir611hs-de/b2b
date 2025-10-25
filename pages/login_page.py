"""
Login Page Object - صفحة تسجيل الدخول
يحتوي على جميع العمليات المتعلقة بصفحة تسجيل الدخول
"""

from playwright.sync_api import Page
from utils.base_page import BasePage
from locators.all_locators import LoginPageLocators

class LoginPage(BasePage):
    """صفحة تسجيل الدخول"""
    
    def __init__(self, page: Page):
        """
        تهيئة صفحة تسجيل الدخول
        
        Args:
            page: كائن Playwright Page
        """
        super().__init__(page)
        self.locators = LoginPageLocators()
        self.page_url = self.config.get('LOGIN_URL')
    
    def navigate_to_login_page(self) -> None:
        """الانتقال إلى صفحة تسجيل الدخول"""
        self.navigate_to(self.page_url)
        self.wait_for_page_load()
    
    def enter_username(self, username: str) -> None:
        """إدخال اسم المستخدم"""
        self.fill(self.locators.USERNAME_INPUT, username)
    
    def enter_password(self, password: str) -> None:
        """إدخال كلمة المرور"""
        self.fill(self.locators.PASSWORD_INPUT, password)
    
    def click_login_button(self) -> None:
        """النقر على زر تسجيل الدخول"""
        self.click(self.locators.LOGIN_BUTTON)
    
    def check_remember_me(self, check: bool = True) -> None:
        """تفعيل أو إلغاء تفعيل خيار تذكرني"""
        if self.is_visible(self.locators.REMEMBER_ME_CHECKBOX):
            current_state = self.get_attribute(self.locators.REMEMBER_ME_CHECKBOX, "checked")
            if (current_state == "true") != check:
                self.click(self.locators.REMEMBER_ME_CHECKBOX)
    
    def perform_login(self, username: str, password: str, remember_me: bool = False) -> None:
        """
        تنفيذ عملية تسجيل الدخول الكاملة
        """
        self.enter_username(username)
        self.enter_password(password)
        if remember_me:
            self.check_remember_me(True)
        self.click_login_button()
    
    def get_error_message(self) -> str:
        """الحصول على رسالة الخطأ"""
        if self.is_visible(self.locators.ERROR_MESSAGE):
            return self.get_text(self.locators.ERROR_MESSAGE)
        return ""
    
    def get_success_message(self) -> str:
        """الحصول على رسالة النجاح"""
        if self.is_visible(self.locators.SUCCESS_MESSAGE):
            return self.get_text(self.locators.SUCCESS_MESSAGE)
        return ""
    
    def is_login_successful(self) -> bool:
        """التحقق من نجاح تسجيل الدخول"""
        self.page.wait_for_timeout(2000)
        current_url = self.get_current_url()
        is_dashboard = "dashboard" in current_url.lower() or "home" in current_url.lower()
        has_error = self.is_visible(self.locators.ERROR_MESSAGE)
        return is_dashboard and not has_error
    
    def click_forgot_password_link(self) -> None:
        """النقر على رابط نسيت كلمة المرور"""
        if self.is_visible(self.locators.FORGOT_PASSWORD_LINK):
            self.click(self.locators.FORGOT_PASSWORD_LINK)
    
    def click_register_link(self) -> None:
        """النقر على رابط إنشاء حساب"""
        if self.is_visible(self.locators.REGISTER_LINK):
            self.click(self.locators.REGISTER_LINK)

    def clear_form(self) -> None:
        """مسح جميع حقول النموذج"""
        if self.is_visible(self.locators.USERNAME_INPUT):
            self.fill(self.locators.USERNAME_INPUT, "")
        if self.is_visible(self.locators.PASSWORD_INPUT):
            self.fill(self.locators.PASSWORD_INPUT, "")
        if self.is_visible(self.locators.REMEMBER_ME_CHECKBOX):
            self.check_remember_me(False)
