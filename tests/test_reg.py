import sys
sys.path.insert(0, '..')

import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators

class TestRegistration:

    def test_successful_registration(self, driver, generate_user_data):
        # Открыть страницу регистрации
        driver.get("https://stellarburgers.nomoreparties.site/register")
        wait = WebDriverWait(driver, 10)

        # Заполнить поля
        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(generate_user_data["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_user_data["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_user_data["password"])
        # Нажать кнопку "Зарегистрироваться"
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        # Ожидаем переход на страницу логина (появление кнопки "Войти")
        wait.until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.current_url == "https://stellarburgers.nomoreparties.site/login"

    def test_registration_invalid_password(self, driver, generate_user_data, generate_invalid_password):
        driver.get("https://stellarburgers.nomoreparties.site/register")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(generate_user_data["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_user_data["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_invalid_password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        # Проверяем появление ошибки "Некорректный пароль"
        error = wait.until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR))
        assert error.is_displayed()