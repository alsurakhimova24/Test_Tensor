import time
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class SabyPage:
    # CSS локаторы
    CONTACTS_LINK = (By.CLASS_NAME, "sbisru-Header-ContactsMenu")
    MORE_OFFICES_BUTTON = (By.CSS_SELECTOR, "div.sbisru-Header-ContactsMenu__items a.sbisru-link")
    TENSOR_BANNER = (By.CSS_SELECTOR, "img[alt*='Разработчик системы Saby — компания «Тензор»']")
    REGION_CHOOSER = (By.CSS_SELECTOR, "span.sbis_ru-Region-Chooser__text")
    PARTNERS = (By.CSS_SELECTOR,'.sbisru-Contacts-List__col [data-qa="items-container"] [data-qa="item"]')
    REGION = (By.CSS_SELECTOR, "ul.sbis_ru-Region-Panel__list-l li")



    # Дополнительная проверка текста элемента

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.url = "https://saby.ru"

    # открыть сайт
    def open(self):
        self.driver.get(self.url)

    # клик контакты
    def click_contacts(self):
        contacts = self.driver.find_element(*self.CONTACTS_LINK)
        contacts.click()

    # клик больше офисов
    def click_more_offices(self):
        more_of = self.driver.find_element(*self.MORE_OFFICES_BUTTON)
        more_of.click()

    # клик на баннер тензор
    def click_banner_tensor(self):
        banner = self.driver.find_element(*self.TENSOR_BANNER)
        banner.click()

    def get_region_text(self) -> str:
        return self.get_region_chooser().text

    def get_region_chooser(self):
        return self.driver.find_element(*self.REGION_CHOOSER)

    def get_partners(self):
        partners = self.driver.find_elements(*self.PARTNERS)
        return partners

    def change_region(self, target_region):
        region_chooser = self.get_region_chooser()
        region_chooser.click()

        time.sleep(1)
        region = self.driver.find_element(*self.REGION)
        region.click()
