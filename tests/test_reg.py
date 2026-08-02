from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators, LoginPageLocators, RegisterPageLocators
from config import BASE_URL, INVALID_PASSWORD


class TestRegistration:

    def test_successful_registration(self, driver, generate_user_data):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        user = generate_user_data
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(user["password"])
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        assert driver.current_url == f"{BASE_URL}login"

    def test_registration_invalid_password(self, driver, generate_user_data):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.PERSONAL_ACCOUNT_BUTTON).click()
        driver.find_element(*LoginPageLocators.REGISTER_LINK).click()
        user = generate_user_data
        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys(user["name"])
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(user["email"])
        # Используем константу INVALID_PASSWORD из config.py
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(INVALID_PASSWORD)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
        error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegisterPageLocators.PASSWORD_ERROR))
        assert error.is_displayed()
