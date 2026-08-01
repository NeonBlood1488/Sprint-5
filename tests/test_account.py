from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators
from conftest import BASE_URL

class TestAccount:

    def test_go_to_personal_account(self, driver, registered_user):
        # Открываем главную страницу сайта
        driver.get(BASE_URL)
        
        # Авторизация пользователя
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        # Ожидаем появления кнопки "Личный кабинет"
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        
        # Переход в личный кабинет
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # ✅ Проверяем URL страницы профиля вместо заголовка
        WebDriverWait(driver, 5).until(
            lambda d: "/account/profile" in d.current_url
        )
        assert "/account/profile" in driver.current_url

    def test_go_to_constructor_from_account(self, driver, registered_user):
        driver.get(BASE_URL)
        # Авторизация пользователя
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # ✅ Проверяем URL страницы профиля
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url
        
        # Переход в конструктор из личного кабинета
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        
        # Ожидаем возврата на главную страницу
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_go_to_main_from_logo(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # ✅ Проверяем URL страницы профиля
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url
        
        # Переход на главную страницу по клику на Лого сайта
        driver.find_element(*MainPageLocators.LOGO).click()
        
        # Ожидаем появления кнопки "Личный кабинет" на главной странице
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_logout(self, driver, registered_user):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        # ✅ Проверяем URL страницы профиля
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url
        
        # Выход из аккаунта (Logout)
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()
        
        # Ожидаем появления кнопки "Войти" (нас должно перекинуть на страницу логина)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.current_url == f"{BASE_URL}login"
