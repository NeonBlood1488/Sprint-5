import pytest
import random
import string
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from config import BASE_URL  # Импортируем константу из config.py
from helpers import register_user  # Импортируем функцию из helpers.py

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
    timestamp = str(int(time.time() * 1000))
    random_number = ''.join(random.choices(string.digits, k=3))
    email = f"{first_name}{last_name}{timestamp}{random_number}@yandex.ru"
    password = "123456"
    name = first_name
    return {"email": email, "password": password, "name": name}

@pytest.fixture
def registered_user(driver, generate_user_data):
    user_data = generate_user_data
    # Вызываем функцию регистрации из helpers вместо примитивной логики
    register_user(driver, user_data)
    return user_data
