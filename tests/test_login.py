from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators, ForgotPasswordPageLocators
from config import BASE_URL   # Импорт главной страницы
from helpers import close_save_modal, register_user  # Добавил импорт register_user

class TestLogin:
    def test_login_from_main_button(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)  # Явная регистрация перед тестом

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        close_save_modal(driver)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_personal_account(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        close_save_modal(driver)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_registration_form(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        close_save_modal(driver)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_forgot_password_form(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*ForgotPasswordPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        close_save_modal(driver)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL
