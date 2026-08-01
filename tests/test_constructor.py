import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import MainPageLocators
from conftest import BASE_URL

class TestConstructor:
    @pytest.mark.parametrize("tab_locator, expected_name", [(MainPageLocators.BUNS_TAB, "Булки"),(MainPageLocators.SAUCES_TAB, "Соусы"),(MainPageLocators.FILLINGS_TAB, "Начинки")])
    def test_constructor_tabs(self, driver, tab_locator, expected_name):
        driver.get(BASE_URL)
        
        
        driver.find_element(*tab_locator).click()    # Нажимаем на вкладку конструктора (Булки, Соусы или Начинки)
        
        
        WebDriverWait(driver, 5).until(EC.attribute_contains(tab_locator, 'class', 'tab_tab_type_current__2BEPc'))  # Ожидаем, что у нажатой вкладки появится CSS-класс активной вкладки
        
        # Получаем элемент после успешного ожидания и проверяем наличие класса
        element = driver.find_element(*tab_locator)
        assert 'tab_tab_type_current__2BEPc' in element.get_attribute('class')
        
        # Проверка того, что текст вкладки соответствует ожидаемому
        tab_text = element.find_element(By.TAG_NAME, "span").text
        assert tab_text == expected_name
