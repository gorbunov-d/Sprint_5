import pytest
from pages.main_page import MainPage
from pages.create_ad_page import CreateAdPage
from pages.profile_page import ProfilePage


class TestCreateAd:
    """Тесты для создания объявлений"""
    
    def test_create_ad_unauthorized_user(self, driver, base_url):
        """Тест попытки создания объявления неавторизованным пользователем"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        main_page.click_create_ad_button()
        
        assert main_page.get_auth_modal_title() == "Чтобы разместить объявление, авторизуйтесь"
    
    def test_create_ad_authorized_user(self, driver, base_url):
        """Тест создания объявления авторизованным пользователем"""
        driver.get(base_url)
        main_page = MainPage(driver)
        
        # Авторизуемся
        email = "test@user.com"
        password = "TestPassword123"
        main_page.login_user(email, password)
        
        # Проверяем, что пользователь авторизован
        assert main_page.is_user_logged_in()
        
        # Нажимаем кнопку создания объявления
        main_page.click_create_ad_button()
        
        # Создаем объявление
        create_ad_page = CreateAdPage(driver)
        assert create_ad_page.is_form_visible()
        
        ad_title = "Тестовое объявление"
        ad_description = "Описание тестового объявления"
        ad_price = 1000
        ad_category = "Электроника"
        ad_city = "Москва"
        ad_condition = "new"
        
        create_ad_page.create_ad(ad_title, ad_description, ad_price, ad_category, ad_city, ad_condition)
        
        # Переходим в профиль
        create_ad_page.click_profile_link()
        
        # Проверяем, что объявление создано
        profile_page = ProfilePage(driver)
        assert profile_page.is_my_ads_section_visible()
        assert profile_page.is_ad_present(ad_title)
