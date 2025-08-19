from .base_page import BasePage
from locators import CreateAdPageLocators


class CreateAdPage(BasePage):
    """Страница создания объявления"""
    
    def fill_title(self, title):
        """Заполнение поля 'Название'"""
        self.send_keys_to_element(CreateAdPageLocators.TITLE_FIELD, title)
    
    def fill_description(self, description):
        """Заполнение поля 'Описание товара'"""
        self.send_keys_to_element(CreateAdPageLocators.DESCRIPTION_FIELD, description)
    
    def fill_price(self, price):
        """Заполнение поля 'Стоимость'"""
        self.send_keys_to_element(CreateAdPageLocators.PRICE_FIELD, str(price))
    
    def select_category(self, category):
        """Выбор категории из dropdown"""
        self.click_element(CreateAdPageLocators.CATEGORY_DROPDOWN)
        from selenium.webdriver.common.by import By
        category_option = (By.XPATH, f"//option[text()='{category}']")
        self.click_element(category_option)
    
    def select_city(self, city):
        """Выбор города из dropdown"""
        self.click_element(CreateAdPageLocators.CITY_DROPDOWN)
        from selenium.webdriver.common.by import By
        city_option = (By.XPATH, f"//option[text()='{city}']")
        self.click_element(city_option)
    
    def select_condition(self, condition):
        """Выбор состояния товара"""
        if condition.lower() == "new":
            self.click_element(CreateAdPageLocators.CONDITION_NEW_RADIO)
        elif condition.lower() == "used":
            self.click_element(CreateAdPageLocators.CONDITION_USED_RADIO)
    
    def click_publish_button(self):
        """Нажатие кнопки 'Опубликовать'"""
        self.click_element(CreateAdPageLocators.PUBLISH_BUTTON)
    
    def click_cancel_button(self):
        """Нажатие кнопки 'Отмена'"""
        self.click_element(CreateAdPageLocators.CANCEL_BUTTON)
    
    def click_profile_link(self):
        """Переход в профиль пользователя"""
        self.click_element(CreateAdPageLocators.PROFILE_LINK)
    
    def fill_ad_form(self, title, description, price, category, city, condition):
        """Заполнение всей формы объявления"""
        self.fill_title(title)
        self.fill_description(description)
        self.fill_price(price)
        self.select_category(category)
        self.select_city(city)
        self.select_condition(condition)
    
    def create_ad(self, title, description, price, category, city, condition):
        """Полный процесс создания объявления"""
        self.fill_ad_form(title, description, price, category, city, condition)
        self.click_publish_button()
    
    def is_form_visible(self):
        """Проверка видимости формы создания объявления"""
        return self.is_element_visible(CreateAdPageLocators.TITLE_FIELD)
