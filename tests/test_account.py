from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators
from config import BASE_URL   # Импорт главной страницы
from helpers import register_user, login_and_go_to_profile

class TestAccount:
    def test_go_to_personal_account(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)  # Предусловие: зареганынй пользователь

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        from helpers import close_save_modal
        close_save_modal(driver)

        # Ждем и кликаем по личному кабинету
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()

        assert WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url) # Проверка URL - объединил ожидание и assert


    def test_go_to_constructor_from_account(self, driver, generate_user_data):   # Проверка перехода из личного кабинета в конструктор
        user_data = generate_user_data
        register_user(driver, user_data)    # Рег
        login_and_go_to_profile(driver, user_data)  # Предусловие: находимся в профиле

        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()   # Клик по кнопке "Конструктор"

        assert WebDriverWait(driver, 5).until(lambda d: d.current_url == BASE_URL)  # Проверка того, что вернулись на главную страничку сайта

    # Проверка перехода из личного кабинета на главную через лого
    def test_go_to_main_from_logo(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)
        login_and_go_to_profile(driver, user_data)

        driver.find_element(*MainPageLocators.LOGO).click()    # Клик по лого

        assert WebDriverWait(driver, 5).until(lambda d: d.current_url == BASE_URL)  # Проверка того, что вернулись на главную страничку сайта

    # А этот тест проверяет выход из аккаунта
    def test_logout(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)
        login_and_go_to_profile(driver, user_data)
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()

        assert WebDriverWait(driver, 5).until(lambda d: d.current_url == f"{BASE_URL}login")  # Проверка того, что перебросило на страницу логина
