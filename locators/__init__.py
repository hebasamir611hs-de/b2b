# ملف __init__.py لمجلد locators

from .all_locators import (
    HomePageLocators,
    HeaderPageLocators,
    FooterPageLocators,
    LoginPageLocators,
    RegistrationPageLocators,
    CommonLocators
)

class Locators:
    """Main Locators Class"""
    Home = HomePageLocators
    Header = HeaderPageLocators
    Footer = FooterPageLocators
    Login = LoginPageLocators
    Registration = RegistrationPageLocators
    Common = CommonLocators
