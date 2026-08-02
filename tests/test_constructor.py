from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators
from config import BASE_URL


class TestConstructor:
    def test_buns_tab_active(self, driver):
        driver.get(BASE_URL)
        # Кликаем на другую вкладку, чтобы "Булки" перестали быть активными по умолчанию
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        # Кликаем на вкладку "Булки"
        driver.find_element(*MainPageLocators.BUNS_TAB).click()
        # Ожидаем появления CSS-класса активной вкладки (без автогенерируемого суффикса)
        WebDriverWait(driver, 5).until(
            lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.BUNS_TAB).get_attribute('class')
        )
        element = driver.find_element(*MainPageLocators.BUNS_TAB)
        assert 'tab_tab_type_current' in element.get_attribute('class')

    def test_buns_tab_text(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        driver.find_element(*MainPageLocators.BUNS_TAB).click()
        WebDriverWait(driver, 5).until(
            lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.BUNS_TAB).get_attribute('class')
        )
        element = driver.find_element(*MainPageLocators.BUNS_TAB)
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == "Булки"

    def test_sauces_tab_active(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        WebDriverWait(driver, 5).until(
            lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.SAUCES_TAB).get_attribute('class')
        )
        element = driver.find_element(*MainPageLocators.SAUCES_TAB)
        assert 'tab_tab_type_current' in element.get_attribute('class')

    def test_sauces_tab_text(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        WebDriverWait(driver, 5).until(
            lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.SAUCES_TAB).get_attribute('class')
        )
        element = driver.find_element(*MainPageLocators.SAUCES_TAB)
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == "Соусы"

    def test_fillings_tab_active(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()
        WebDriverWait(driver, 5).until(
            lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.FILLINGS_TAB).get_attribute('class')
        )
        element = driver.find_element(*MainPageLocators.FILLINGS_TAB)
        assert 'tab_tab_type_current' in element.get_attribute('class')

    def test_fillings_tab_text(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()
        WebDriverWait(driver, 5).until(
            lambda d: 'tab_tab_type_current' in d.find_element(*MainPageLocators.FILLINGS_TAB).get_attribute('class')
        )
        element = driver.find_element(*MainPageLocators.FILLINGS_TAB)
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == "Начинки"
