import pytest
from pages.main_page import MainPage


class TestLogin:
    """Тесты для авторизации пользователей"""
    
    def test_successful_login(self, driver, base_url):
        """Тест успешной авторизации пользователя"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        email = "test@user.com"
        password = "TestPassword123"
        
        main_page.login_user(email, password)
        
        assert main_page.is_user_logged_in()
        assert main_page.get_user_name() == "User"
    
    def test_login_with_invalid_credentials(self, driver, base_url):
        """Тест авторизации с некорректными данными"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        invalid_email = "invalid@user.com"
        invalid_password = "WrongPassword123"
        
        main_page.click_login_register_button()
        main_page.fill_login_form(invalid_email, invalid_password)
        main_page.click_login_button()
        
        assert not main_page.is_user_logged_in()
