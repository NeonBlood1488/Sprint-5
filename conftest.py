import pytest
import random
import string
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators

BASE_URL = "https://stellarburgers.education-services.ru/"   # Главная страница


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
    
    # ГЕНЕРАЦИЯ 100% УНИКАЛЬНОГО EMAIL:
    unique_id = str(int(time.time() * 1000))
    random_number = ''.join(random.choices(string.digits, k=3))
    email = f"{first_name}{last_name}{unique_id}{random_number}@yandex.ru"
    
    password = "123456"
    name = first_name
    return {"email": email, "password": password, "name": name}


@pytest.fixture
def generate_invalid_password():
    return "12345"


@pytest.fixture
def registered_user(driver, generate_user_data):
    user_data = generate_user_data
    driver.get(BASE_URL)
    
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))  # Ждем загрузки главной страницы перед кликом
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()   # Потом уже кликаем
    
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK))
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
    
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT))
    
    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user_data["name"])
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
    
    # Ожидаем появления кнопки "Войти" (успешная регистрация)
    # Увеличили таймаут до 7 секунд для надежности
    WebDriverWait(driver, 7).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
    return user_data
