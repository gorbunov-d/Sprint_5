from .base_page import BasePage
from locators import MainPageLocators, ModalLocators


class MainPage(BasePage):
    """Главная страница сайта объявлений"""
    
    def click_login_register_button(self):
        """Нажатие кнопки 'Вход и регистрация'"""
        self.click_element(MainPageLocators.LOGIN_REGISTER_BUTTON)
    
    def click_no_account_button(self):
        """Нажатие кнопки 'Нет аккаунта'"""
        self.click_element(MainPageLocators.NO_ACCOUNT_BUTTON)
    
    def click_already_have_account_button(self):
        """Нажатие кнопки 'Уже есть аккаунт'"""
        self.click_element(MainPageLocators.ALREADY_HAVE_ACCOUNT_BUTTON)
    
    def fill_register_form(self, email, password, confirm_password):
        """Заполнение формы регистрации"""
        self.send_keys_to_element(MainPageLocators.REGISTER_EMAIL_FIELD, email)
        self.send_keys_to_element(MainPageLocators.REGISTER_PASSWORD_FIELD, password)
        self.send_keys_to_element(MainPageLocators.REGISTER_CONFIRM_PASSWORD_FIELD, confirm_password)
    
    def click_create_account_button(self):
        """Нажатие кнопки 'Создать аккаунт'"""
        self.click_element(MainPageLocators.CREATE_ACCOUNT_BUTTON)
    
    def fill_login_form(self, email, password):
        """Заполнение формы авторизации"""
        self.send_keys_to_element(MainPageLocators.LOGIN_EMAIL_FIELD, email)
        self.send_keys_to_element(MainPageLocators.LOGIN_PASSWORD_FIELD, password)
    
    def click_login_button(self):
        """Нажатие кнопки 'Войти'"""
        self.click_element(MainPageLocators.LOGIN_BUTTON)
    
    def click_logout_button(self):
        """Нажатие кнопки 'Выйти'"""
        self.click_element(MainPageLocators.LOGOUT_BUTTON)
    
    def click_create_ad_button(self):
        """Нажатие кнопки 'Разместить объявление'"""
        self.click_element(MainPageLocators.CREATE_AD_BUTTON)
    
    def close_modal(self):
        """Закрытие модального окна"""
        try:
            self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)
        except:
            pass
    
    def is_user_logged_in(self):
        """Проверка, авторизован ли пользователь"""
        return self.is_element_visible(MainPageLocators.USER_AVATAR) and self.is_element_visible(MainPageLocators.USER_NAME)
    
    def get_user_name(self):
        """Получение имени пользователя"""
        return self.get_element_text(MainPageLocators.USER_NAME)
    
    def is_login_register_button_visible(self):
        """Проверка видимости кнопки 'Вход и регистрация'"""
        return self.is_element_visible(MainPageLocators.LOGIN_REGISTER_BUTTON)
    
    def get_auth_modal_title(self):
        """Получение заголовка модального окна авторизации"""
        return self.get_element_text(MainPageLocators.AUTH_MODAL_TITLE)
    
    def get_error_message(self):
        """Получение сообщения об ошибке"""
        return self.get_element_text(MainPageLocators.ERROR_MESSAGE)
    
    def are_error_fields_visible(self):
        """Проверка наличия полей с ошибками"""
        error_fields = self.find_elements(MainPageLocators.ERROR_FIELDS)
        return len(error_fields) > 0
    
    def is_login_modal_visible(self):
        """Проверка видимости модального окна авторизации"""
        return self.is_element_visible(ModalLocators.LOGIN_MODAL)
    
    def get_login_modal_title(self):
        """Получение заголовка модального окна входа"""
        return self.get_element_text(ModalLocators.LOGIN_MODAL_TITLE)
    
    def get_register_modal_title(self):
        """Получение заголовка модального окна регистрации"""
        return self.get_element_text(ModalLocators.REGISTER_MODAL_TITLE)
    
    def register_user(self, email, password, confirm_password):
        """Полный процесс регистрации пользователя"""
        self.click_login_register_button()
        self.click_no_account_button()
        self.fill_register_form(email, password, confirm_password)
        self.click_create_account_button()
    
    def login_user(self, email, password):
        """Полный процесс авторизации пользователя"""
        self.click_login_register_button()
        self.fill_login_form(email, password)
        self.click_login_button()
    
    def logout_user(self):
        """Полный процесс выхода из системы"""
        self.click_logout_button()
