import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators
from config import BASE_URL

class TestConstructor:
    # (локатор вкладки и "need_preclick", когда нужно предварительно кликнуть на "Соусы")
    @pytest.mark.parametrize("tab_locator, need_preclick", [
        (MainPageLocators.BUNS_TAB, True),
        (MainPageLocators.SAUCES_TAB, False),
        (MainPageLocators.FILLINGS_TAB, False)])
    def test_tab_active(self, driver, tab_locator, need_preclick):
        driver.get(BASE_URL)
        if need_preclick:
            driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        driver.find_element(*tab_locator).click()
        WebDriverWait(driver, 5).until(lambda d: 'tab_tab_type_current' in d.find_element(*tab_locator).get_attribute('class')) # Ждем-с появления активного класса
        element = driver.find_element(*tab_locator)
        assert 'tab_tab_type_current' in element.get_attribute('class')

    # (локатор вкладки, ожидаемый текст, нужно ли предварительно кликнуть на "Соусы")
    @pytest.mark.parametrize("tab_locator, expected_text, need_preclick", [
        (MainPageLocators.BUNS_TAB, "Булки", True),
        (MainPageLocators.SAUCES_TAB, "Соусы", False),
        (MainPageLocators.FILLINGS_TAB, "Начинки", False)])
    def test_tab_text(self, driver, tab_locator, expected_text, need_preclick):
        driver.get(BASE_URL)
        if need_preclick:
            driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        driver.find_element(*tab_locator).click()
        # Ждём активации вкладки
        WebDriverWait(driver, 5).until(lambda d: 'tab_tab_type_current' in d.find_element(*tab_locator).get_attribute('class'))
        element = driver.find_element(*tab_locator)
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == expected_text
