from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators, ForgotPasswordPageLocators, AccountPageLocators
from conftest import BASE_URL


class TestLogin:

    def _close_save_modal(self, driver):
        """Вспомогательный метод для закрытия модального окна с кнопкой 'Сохранить'"""
        try:
            save_button = WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable(AccountPageLocators.SAVE_BUTTON)
            )
            save_button.click()
        except TimeoutException:
            pass  # Окно не появилось — продолжаем

    def test_login_from_main_button(self, driver, registered_user):
        # Открываем главную страницу сайта
        driver.get(BASE_URL)
        
        # Нажимаем кнопку "Войти в аккаунт" на главной странице
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        
        # Вводим email и пароль
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        
        # Нажимаем кнопку "Войти"
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        # Закрываем модальное окно с кнопкой "Сохранить", если оно появилось
        self._close_save_modal(driver)
        
        # Ожидаем появления кнопки "Личный кабинет"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        
        # Проверяем, что после входа мы вернулись на главную страницу
        assert driver.current_url == BASE_URL

    def test_login_from_personal_account(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        # Закрываем модальное окно с кнопкой "Сохранить"
        self._close_save_modal(driver)
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_registration_form(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegisterPageLocators.LOGIN_LINK).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        # Закрываем модальное окно с кнопкой "Сохранить"
        self._close_save_modal(driver)
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_login_from_forgot_password_form(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.FORGOT_PASSWORD_LINK).click()
        driver.find_element(*ForgotPasswordPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        # Закрываем модальное окно с кнопкой "Сохранить"
        self._close_save_modal(driver)
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL
