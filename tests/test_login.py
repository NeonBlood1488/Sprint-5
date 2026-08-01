from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators, ForgotPasswordPageLocators
from conftest import BASE_URL


class TestLogin:
    def test_login_from_main_button(self, driver, registered_user):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()   # Нажимаем кнопку "Войти в аккаунт" на главной странице
        
        # Вводим email и пароль
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()     # Нажимаем кнопку "Войти"
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))  # Ожидаем появления кнопки "Личный кабинет"
        assert driver.current_url == BASE_URL    # Проверка того, что после входа мы вернулись на главную страницу

    def test_login_from_personal_account(self, driver, registered_user):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_registration_form(self, driver, registered_user):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()    # Переходим на страницу регистрации по ссылке "Зарегистрироваться"
        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()    # Со страницы регистрации переходим обратно на страницу входа по ссылке "Войти"
        
        # Вводим email и пароль
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()    # Нажимаем кнопку "Войти"

        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_forgot_password_form(self, driver, registered_user):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()    # Переходим на страницу восстановления пароля
        driver.find_element(*ForgotPasswordPageLocators.LOGIN_BUTTON).click()   # Со страницы восстановления пароля переходим обратно на страницу входа по кнопке "Войти"
        
        # Вводим email и пароль
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()    # Нажимаем кнопку "Войти"
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL
