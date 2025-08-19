from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы"""
    
    # Кнопки авторизации
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    ALREADY_HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Уже есть аккаунт')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    
    # Поля формы регистрации
    REGISTER_EMAIL_FIELD = (By.XPATH, "//input[@name='email']")
    REGISTER_PASSWORD_FIELD = (By.XPATH, "//input[@name='password']")
    REGISTER_CONFIRM_PASSWORD_FIELD = (By.XPATH, "//input[@name='submitPassword']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    
    # Поля формы авторизации
    LOGIN_EMAIL_FIELD = (By.XPATH, "//input[@name='email']")
    LOGIN_PASSWORD_FIELD = (By.XPATH, "//input[@name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    
    # Элементы пользователя (после авторизации)
    USER_AVATAR = (By.CSS_SELECTOR, "[class*='avatar']")
    USER_NAME = (By.XPATH, "//span[contains(text(), 'User')]")
    
    # Кнопка создания объявления
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    
    # Модальное окно авторизации
    AUTH_MODAL_TITLE = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
    
    # Сообщения об ошибках
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[class*='error']")
    ERROR_FIELDS = (By.CSS_SELECTOR, "[class*='error']")
    
    # Кнопка закрытия модального окна
    CLOSE_MODAL_BUTTON = (By.CSS_SELECTOR, "[class*='popUp_XBtn']")


class CreateAdPageLocators:
    """Локаторы страницы создания объявления"""
    
    # Поля формы
    TITLE_FIELD = (By.XPATH, "//input[@name='name']")
    DESCRIPTION_FIELD = (By.XPATH, "//textarea[@name='description']")
    PRICE_FIELD = (By.XPATH, "//input[@name='price']")
    
    # Dropdown элементы
    CATEGORY_DROPDOWN = (By.XPATH, "//input[@name='category']")
    CITY_DROPDOWN = (By.XPATH, "//input[@name='city']")
    
    # Radio кнопки состояния товара
    CONDITION_NEW_RADIO = (By.XPATH, "//input[@name='condition'][@value='new']")
    CONDITION_USED_RADIO = (By.XPATH, "//input[@name='condition'][@value='used']")
    
    # Кнопки
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")
    CANCEL_BUTTON = (By.XPATH, "//button[contains(text(), 'Отмена')]")
    
    # Навигация
    PROFILE_LINK = (By.XPATH, "//a[contains(text(), 'Профиль')]")
    
    # Заголовок формы
    FORM_TITLE = (By.XPATH, "//h1[contains(text(), 'Создать объявление')]")


class ProfilePageLocators:
    """Локаторы страницы профиля"""
    
    # Блок моих объявлений
    MY_ADS_SECTION = (By.XPATH, "//h2[contains(text(), 'Мои объявления')]")
    AD_ITEM = (By.CSS_SELECTOR, "[class*='adItem']")
    AD_TITLE = (By.CSS_SELECTOR, "[class*='adTitle']")
    
    # Кнопка выхода
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")


class ModalLocators:
    """Локаторы модальных окон"""
    
    # Модальное окно авторизации
    LOGIN_MODAL = (By.CSS_SELECTOR, "[class*='homePage_modal']")
    
    # Заголовки модальных окон
    LOGIN_MODAL_TITLE = (By.XPATH, "//h1[contains(text(), 'Войти')]")
    REGISTER_MODAL_TITLE = (By.XPATH, "//h1[contains(text(), 'Зарегистрироваться')]")
    AUTH_REQUIRED_TITLE = (By.XPATH, "//h1[contains(text(), 'Чтобы разместить объявление, авторизуйтесь')]")
    
    # Кнопка "Забыли пароль?"
    FORGOT_PASSWORD_BUTTON = (By.XPATH, "//button[contains(text(), 'Забыли пароль?')]")
