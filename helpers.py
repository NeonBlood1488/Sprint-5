import random
import string
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators, AccountPageLocators
from config import BASE_URL   # Импорт главной страницы

def generate_user_data(): ### Перенес сюда
    first_name = "Test"
    last_name = "User"
    timestamp = str(int(time.time() * 1000))
    random_number = ''.join(random.choices(string.digits, k=3))
    email = f"{first_name}{last_name}{timestamp}{random_number}@yandex.ru"
    password = "123456"
    name = first_name
    return {"email": email, "password": password, "name": name}

def register_user(driver, user_data):
    driver.get(BASE_URL)
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginPageLocators.REGISTER_LINK))
    driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT))
    driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user_data["name"])
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
    WebDriverWait(driver, 7).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))

def close_save_modal(driver):
    try:
        save_button = WebDriverWait(driver, 3).until(EC.element_to_be_clickable(AccountPageLocators.SAVE_BUTTON))
        save_button.click()
    except:
        pass

### Новая функция: логин и переход в личный кабинет
def login_and_go_to_profile(driver, user_data):
    driver.get(BASE_URL)
    driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
    driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    close_save_modal(driver)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)) # Ожидание появления кнопки личного кабинета (успешный вход)
    driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()                 # Переход в личный кабинет
    WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)          # Ждём загрузки страницы профиля
