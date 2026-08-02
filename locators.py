from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")       # Кнопка "Войти в аккаунт"
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link') and @href='/account']")   ### Исправленный локатор для кнопки "Личный кабинет"
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")               # Кнопка "Конструктор"
    LOGO = (By.XPATH, "//a[@href='/']")                                        ### Новый локатор для логотипа Stellar Burgers
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")                # Разделы конструктора
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")              # Разделы конструктора
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")          # Разделы конструктора

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")          # Поле Email
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")      # Поле Пароль
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")                                 # Кнопка "Войти"
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")                        # Ссылка "Зарегистрироваться"
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")                # Ссылка "Восстановить пароль"

class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")        # Поле "Имя"
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")     # Поле "Email"
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input") # Поле Пароль
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")            # Кнопка "Зарегистрироваться"
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")      # Ошибка для пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")                                   # Ссылка на странице регистрации
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")                         # Кнопка "Сохранить" во всплывающем окне подтверждения

class ForgotPasswordPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//a[text()='Войти']")          # Кнопка "Войти" на странице восстановления

class AccountPageLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button')]")    # Кнопка "Выйти" в личном кабинете     
    PROFILE_TITLE = (By.XPATH, "//h2[text()='Профиль']")      # Заголовок "Профиль" (для проверки входа)
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")  # Кнопка "Сохранить" в модальном окне
