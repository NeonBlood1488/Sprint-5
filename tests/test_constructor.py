import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators
from config import BASE_URL

class TestConstructor:
    def test_buns_tab_active(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        driver.find_element(*MainPageLocators.BUNS_TAB).click()
        WebDriverWait(driver, 5).until(lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.BUNS_TAB).get_attribute('class'))
        element = driver.find_element(*MainPageLocators.BUNS_TAB)
        assert 'tab_tab_type_current' in element.get_attribute('class')

    def test_buns_tab_text(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        driver.find_element(*MainPageLocators.BUNS_TAB).click()
        WebDriverWait(driver, 5).until(lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.BUNS_TAB).get_attribute('class'))
        element = driver.find_element(*MainPageLocators.BUNS_TAB)
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == "Булки"

    @pytest.mark.parametrize("tab_locator", [
        MainPageLocators.SAUCES_TAB,
        MainPageLocators.FILLINGS_TAB])
    def test_tab_active(self, driver, tab_locator):
        driver.get(BASE_URL)
        driver.find_element(*tab_locator).click()
        WebDriverWait(driver, 5).until(lambda d: 'tab_tab_type_current' in d.find_element(*tab_locator).get_attribute('class'))
        element = driver.find_element(*tab_locator)
        assert 'tab_tab_type_current' in element.get_attribute('class')

    @pytest.mark.parametrize("tab_locator, expected_text", [
        (MainPageLocators.SAUCES_TAB, "Соусы"),
        (MainPageLocators.FILLINGS_TAB, "Начинки")])
    def test_tab_text(self, driver, tab_locator, expected_text):
        driver.get(BASE_URL)
        driver.find_element(*tab_locator).click()
        WebDriverWait(driver, 5).until(lambda d: 'tab_tab_type_current' in d.find_element(*tab_locator).get_attribute('class'))
        element = driver.find_element(*tab_locator)
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == expected_text
