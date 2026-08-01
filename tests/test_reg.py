from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from conftest import BASE_URL


class TestRegistration:

    def test_successful_registration(self, driver, generate_user_data):
        # Открываем главную страницу сайта
        driver.get(BASE_URL)

        # Переходим на страницу входа через кнопку "Личный кабинет"
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        # Переходим на страницу регистрации по ссылке "Зарегистрироваться"
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        # Получаем тестовые данные пользователя из фикстуры
        user = generate_user_data

        # Заполняем поля формы регистрации
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user["password"])

        # Нажимаем кнопку "Зарегистрироваться"
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        # Ожидаем появления кнопки "Войти" на странице логина
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)
        )

        # Проверяем, что текущий URL соответствует странице входа
        assert driver.current_url == f"{BASE_URL}login"

    def test_registration_invalid_password(self, driver, generate_user_data, generate_invalid_password):
        # Открываем главную страницу сайта
        driver.get(BASE_URL)

        # Переходим на страницу входа через кнопку "Личный кабинет"
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        # Переходим на страницу регистрации по ссылке "Зарегистрироваться"
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        # Получаем тестовые данные пользователя
        user = generate_user_data

        # Заполняем поля имени и email корректными данными
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])

        # Вводим невалидный пароль (менее 6 символов)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_invalid_password)

        # Нажимаем кнопку "Зарегистрироваться"
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        # Ожидаем появления сообщения об ошибке некорректного пароля
        error = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR)
        )

        # Проверяем, что сообщение об ошибке отображается
        assert error.is_displayed()
