import pytest
from pages.main_page import MainPage


class TestLogout:
    """Тесты для выхода из системы"""
    
    def test_successful_logout(self, driver, base_url):
        """Тест успешного выхода из системы"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        # Сначала авторизуемся
        email = "test@user.com"
        password = "TestPassword123"
        main_page.login_user(email, password)
        
        # Проверяем, что пользователь авторизован
        assert main_page.is_user_logged_in()
        
        # Выходим из системы
        main_page.logout_user()
        
        # Проверяем, что пользователь вышел
        assert not main_page.is_user_logged_in()
        assert main_page.is_login_register_button_visible()
