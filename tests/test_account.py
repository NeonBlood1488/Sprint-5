from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, AccountPageLocators, LoginPageLocators
from config import BASE_URL   # Импорт главной страницы
from helpers import register_user  # добавлен импорт

class TestAccount:
    def test_go_to_personal_account(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url

    def test_go_to_constructor_from_account(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_go_to_main_from_logo(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url
        driver.find_element(*MainPageLocators.LOGO).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        assert driver.current_url == BASE_URL

    def test_logout(self, driver, generate_user_data):
        user_data = generate_user_data
        register_user(driver, user_data)

        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT))
        driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(user_data["email"])
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(user_data["password"])
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(MainPageLocators.PERSONAL_ACCOUNT_BUTTON))
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(lambda d: "/account/profile" in d.current_url)
        assert "/account/profile" in driver.current_url
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.current_url == f"{BASE_URL}login"
