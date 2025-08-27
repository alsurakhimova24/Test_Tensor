from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import NoSuchElementException


class TensorPage:
    # CSS локаторы
    POWER_IN_PEOPLE = (By.CLASS_NAME, "tensor_ru-Index__card-title tensor_ru-pb-16")
    ABOUT = (By.CSS_SELECTOR, "a[href*='/about']")
    WORK = (By.CLASS_NAME, "tensor_ru-header-h2 tensor_ru-About__block-title")
    IMAGES = (By.CLASS_NAME, "tensor_ru-About__block3-image")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.url = "https://tensor.ru/"

    # открыть сайт тензор
    def open(self):
        self.driver.get(self.url)

    # найти сила в людях
    def find_power_in_people(self):
        try:
            pip = self.driver.find_element(*self.POWER_IN_PEOPLE)
            print("Элемент 'Сила в людях' найден: True")
            return True
        except NoSuchElementException:
            print("Ошибка: Элемент 'Сила в людях' не найден на странице")
            return False

    # клик подробнее
    def click_about(self):
        about = self.driver.find_element(*self.ABOUT)
        about.click()

    # найти работаем
    def find_work(self):
        try:
            work = self.driver.find_element(*self.WORK)
            print("Элемент 'Работаем' найден: True")
            return True
        except NoSuchElementException:
            print("Ошибка: Элемент 'Работаем' не найден на странице")
            return False

    def get_images(self):
        return self.driver.find_elements(*self.IMAGES)

    def get_image_dimensions(self, image_element):
        width = image_element.get_attribute("width")
        height = image_element.get_attribute("height")
        return int(width), int(height) if width and height else (None, None)

    def check_all_images_have_same_dimensions(self):
        images = self.get_images()
        dimensions_list = []
        for image in images:
            width, height = self.get_image_dimensions(image)
            dimensions_list.append((width, height))
        first_dimension = dimensions_list[0]
        for dimension in dimensions_list[1:]:
            if dimension[0] != first_dimension[0] or dimension[1] != first_dimension[1]:
                return False
        return True
