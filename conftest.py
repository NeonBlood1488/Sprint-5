import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import random
import string

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def generate_user_data():
    first_name = "Test"
    last_name = "User"
    random_number = ''.join(random.choices(string.digits, k=3))    # формат: имя_фамилия_номер_которты_любые_3 цифры@домен
    email = f"{first_name}_{last_name}_{random_number}@yandex.ru"
    password = "123456"  # минимальный пароль 6 символов
    name = first_name
    return {"email": email, "password": password, "name": name}

@pytest.fixture
def generate_invalid_password():    # генерация пароля с ошибкой (т.к. короткий)
    return "12345"  # менее 6 символов