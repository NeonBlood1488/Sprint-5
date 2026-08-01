import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import random
import string
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators

BASE_URL = "https://stellarburgers.education-services.ru/"    # URL сайта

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
    random_number = ''.join(random.choices(string.digits, k=3))
    email = f"{first_name}_{last_name}_{random_number}@yandex.ru"
    password = "123456"  # минимальная длина 6 символов
    name = first_name
    return {"email": email, "password": password, "name": name}

@pytest.fixture
def generate_invalid_password():    # Неверный пароль
    return "12345"    # Менее 6 символов

@pytest.fixture
def registered_user(driver, generate_user_data):
    user_data = generate_user_data
    driver.get(BASE_URL)
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()    # Переход на страницу логина через "Личный кабинет"
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()             # Переход на страницу регистрации
    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user_data["name"])             # Заполнение формы регистрации
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user_data["email"])           # Заполнение формы регистрации
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])     # Заполнение формы регистрации
    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))  # Ожидание появления кнопки "Войти"
    return user_data
