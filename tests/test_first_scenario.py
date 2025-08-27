import time
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from pages.saby_pages import SabyPage
from pages.tensor_pages import TensorPage


def test_saby(initialize_webdriver):
    wait = WebDriverWait(initialize_webdriver, 5)
    # на главной саби
    first = SabyPage(initialize_webdriver)
    first.open()
    first.click_contacts()
    first.click_more_offices()
    time.sleep(2)
    first.click_banner_tensor()

    # Переход в новую вкладку
    current = initialize_webdriver.current_window_handle
    wait.until(lambda d: len(d.window_handles) > 1)
    new_window = [w for w in initialize_webdriver.window_handles if w != current][0]
    initialize_webdriver.switch_to.window(new_window)

    # на сайте тензор
    second = TensorPage(initialize_webdriver)
    second.open()
    second.find_power_in_people()
    second.click_about()
    second.find_work()
    second.get_images()
    second.get_image_dimensions()
    second.check_all_images_have_same_dimensions()
