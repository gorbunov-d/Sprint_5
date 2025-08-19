import pytest
import random
import string
from pages.main_page import MainPage


class TestRegistration:
    """Тесты для регистрации пользователей"""
    
    def generate_random_email(self):
        """Генерация случайного email"""
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
        domain = ''.join(random.choices(string.ascii_lowercase, k=5))
        return f"{username}@{domain}.com"
    
    def test_successful_registration(self, driver, base_url):
        """Тест успешной регистрации пользователя"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        email = self.generate_random_email()
        password = "TestPassword123"
        
        main_page.register_user(email, password, password)
        
        assert main_page.is_user_logged_in()
        assert main_page.get_user_name() == "User"
    
    def test_registration_with_invalid_email(self, driver, base_url):
        """Тест регистрации с некорректным email"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        invalid_email = "invalid_email"
        password = "TestPassword123"
        
        main_page.click_login_register_button()
        main_page.click_no_account_button()
        main_page.fill_register_form(invalid_email, password, password)
        main_page.click_create_account_button()
        
        assert main_page.are_error_fields_visible()
        assert "Ошибка" in main_page.get_error_message()
    
    def test_registration_existing_user(self, driver, base_url):
        """Тест регистрации уже существующего пользователя"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        # Используем фиксированный email для существующего пользователя
        existing_email = "existing@user.com"
        password = "TestPassword123"
        
        main_page.click_login_register_button()
        main_page.click_no_account_button()
        main_page.fill_register_form(existing_email, password, password)
        main_page.click_create_account_button()
        
        assert main_page.are_error_fields_visible()
        assert "Ошибка" in main_page.get_error_message()
