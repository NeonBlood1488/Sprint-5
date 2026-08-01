from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators
from conftest import BASE_URL  # ✅ Импортируем правильный базовый URL

class TestAccount:
    def test_go_to_personal_account(self, driver, registered_user):
        driver.get(BASE_URL)

        # Авторизация пользователя
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))    # Ожидаем появления кнопки "Личный кабинет"
        
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()    # Переход в личный кабинет
        
        # Ожидаем появления заголовка "Профиль" и проверяем, что он отображается
        profile_title = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))
        assert profile_title.is_displayed()

    def test_go_to_constructor_from_account(self, driver, registered_user):
        driver.get(BASE_URL)

        # Авторизация пользователя
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        
        
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()      # Переход в личный кабинет
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))    # Немного ждем
        
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()    # Переход в конструктор из личного кабинета
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))  # Ожидаем возврата на главную страницу (появления кнопки "Личный кабинет")
        assert driver.current_url == BASE_URL     # Проверяем, что текущий URL соответствует главной странице

    def test_go_to_main_from_logo(self, driver, registered_user):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))
        
        driver.find_element(*MainPageLocators.LOGO).click()    # 3. Переход на главную страницу по клику на Лого сайта
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))   # Ожидаем появления кнопки "Личный кабинет" на главной странице
        assert driver.current_url == BASE_URL

    def test_logout(self, driver, registered_user):
        driver.get(BASE_URL)

        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_TITLE))
        
        
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()     # Выход из аккаунта (Logout)
        
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON)) # Ожидаем появления кнопки "Войти" (нас должно перекинуть на страницу логина)
        assert driver.current_url == f"{BASE_URL}login"     # Проверяем, что текущий URL соответствует странице входа
