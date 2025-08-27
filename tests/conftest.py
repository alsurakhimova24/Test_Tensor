import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
# инициализация драйвера
def initialize_webdriver():
    chrome_options = Options()
    chrome_options.add_argument("--disable-extensions")
    driver = webdriver.Chrome(options=chrome_options)
    return driver
