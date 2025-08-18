from .base_page import BasePage
from locators import ProfilePageLocators


class ProfilePage(BasePage):
    """Страница профиля пользователя"""
    
    def is_my_ads_section_visible(self):
        """Проверка видимости блока 'Мои объявления'"""
        return self.is_element_visible(ProfilePageLocators.MY_ADS_SECTION)
    
    def get_ads_count(self):
        """Получение количества объявлений"""
        ads = self.find_elements(ProfilePageLocators.AD_ITEM)
        return len(ads)
    
    def get_ad_titles(self):
        """Получение названий всех объявлений"""
        ad_titles = self.find_elements(ProfilePageLocators.AD_TITLE)
        return [title.text for title in ad_titles]
    
    def is_ad_present(self, ad_title):
        """Проверка наличия объявления с заданным названием"""
        ad_titles = self.get_ad_titles()
        return ad_title in ad_titles
