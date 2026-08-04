from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from config import BASE_URL, INVALID_PASSWORD
from helpers import generate_user_data ### Добавил импорт generate_user_data

class TestRegistration:
    def test_successful_registration(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        user = generate_user_data()
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.current_url == f"{BASE_URL}login"

    def test_registration_invalid_password(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        user = generate_user_data()
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(INVALID_PASSWORD)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        assert WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR)).is_displayed() # Ожидание элемента перенес внутрь ассерта
