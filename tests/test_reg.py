from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from conftest import BASE_URL

class TestRegistration:
    def test_successful_registration(self, driver, generate_user_data):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()  # Переходим на страницу входа через кнопку "Личный кабинет"
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()    # Переходим на страницу регистрации по ссылке "Зарегистрироваться"

        user = generate_user_data    # Получаем тестовые данные пользователя из фикстурки

        # Заполняем поля формы регистрации
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()    # Регаемся

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))    # Ожидаем появления кнопки "Войти" на странице логина
        assert driver.current_url == f"{BASE_URL}login"    # Проверка того, что текущий URL соответствует странице входа

    def test_registration_invalid_password(self, driver, generate_user_data, generate_invalid_password):
        driver.get("https://stellarburgers.nomoreparties.site/")

        # Переход на страницу входа, затем на страницу регистрации
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click() 
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()

        user = generate_user_data

        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])     # Заполняем поле имени корректными данными
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])   # Заполняем поле email корректными данными

        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(generate_invalid_password)    # Вводим невалидный пароль (менее 6 символов)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR)) # Ожидаем появления сообщения об ошибке некорректного пароля
        assert error.is_displayed()
