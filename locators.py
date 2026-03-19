from selenium.webdriver.common.by import By

# Локаторы для главной страницы
class MainPageLocators:

    # Кнопка открытия модального окна входа/регистрации
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[@type='button' and text()='Вход и регистрация']")
    # Кнопка перехода к созданию объявления
    POST_AD_BUTTON = (By.XPATH, "//button[@type='button' and text()='Разместить объявление']")

# Локаторы для модального окна входа
class LoginModalLocators:

    # Поле ввода email
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    # Кнопка 'Войти'
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit' and text()='Войти']")
    # Кнопка перехода к регистрации
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[@type='button' and text()='Нет аккаунта']")

# Локаторы для модального окна регистрации нового пользователя
class RegistrationModalLocators:

    # Поле ввода email для регистрации
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    # Поле подтверждения пароля
    CONFIRM_PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Повторите пароль']")
    # Кнопка создания аккаунта
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[@type='submit' and text()='Создать аккаунт']")
    # Кнопка возврата ко входу
    ALREADY_HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[@type='button' and text()='Уже есть аккаунт']")
    # Текст ошибки валидации полей
    ERROR_TEXT = (By.CLASS_NAME, "input_span__yWPqB")
    # Контейнер с ошибкой полей
    ERROR_CONTAINER_CSS = (By.CSS_SELECTOR, ".input_inputError__fLUP9")

# Локаторы для страницы профиля пользователя
class ProfilePageLocators:

    # Кнопка выхода из аккаунта
    LOGOUT_BUTTON = (By.XPATH, "//button[@type='button' and text()='Выйти']")
    # Кнопка создания объявления в профиле
    POST_AD_BUTTON = (By.XPATH, "//button[@type='button' and text()='Разместить объявление']")
    # Элемент аватара пользователя
    AVATAR_SVG = (By.CLASS_NAME, "circleSmall")
    # Имя пользователя в профиле
    USER_NAME = (By.CLASS_NAME, "profileText")

# Локаторы для модального окна, требующего авторизацию
class AuthRequiredModalLocators:

    # Модальное окно авторизации
    MODAL_CONTAINER = (By.CLASS_NAME, "popUp_shell__LuyqR")
    # Заголовок модального окна
    TITLE = (By.XPATH, "//h1[contains(text(), 'авторизуйтесь')]")
    # Поле ввода email
    EMAIL_INPUT = (By.XPATH, "//input[@placeholder='Введите Email']")
    # Поле ввода пароля
    PASSWORD_INPUT = (By.XPATH, "//input[@placeholder='Пароль']")
    # Кнопка входа
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit' and text()='Войти']")
    # Кнопка перехода к регистрации
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[@type='button' and text()='Нет аккаунта']")

# Локаторы для формы создания нового объявления
class CreateAdLocators:

    # Поле ввода названия объявления
    TITLE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Название']")
    # Поле ввода описания товара
    DESCRIPTION_INPUT_BY_XPATH = (By.XPATH, "//textarea[@placeholder='Описание товара']")
    # Поле ввода цены
    PRICE_INPUT_BY_XPATH = (By.XPATH, "//input[@placeholder='Стоимость']")
    # Кнопка выбора категории
    DROPDOWN_BUTTON_CATEGORY = (By.XPATH, "//button[contains(@class, 'dropDownMenu_arrowDown')]")
    # Опция выбора категории "Технологии"
    TECHNOLOGY_BY_CLASS = (By.XPATH, "//button[.//span[text()='Технологии']]")
    # Кнопка выбора города
    DROPDOWN_BUTTON_CITY = (By.CLASS_NAME, "dropDownMenu_arrowDown__pfGL1")
    # Список доступных городов
    CITY_LIST = (By.CLASS_NAME, "dropDownMenu_options__CmHmm")
    # Опция выбора города "Санкт-Петербург"
    SAINT_PETERSBURG = (By.XPATH, "//button[.//span[text()='Санкт-Петербург']]")
    # Радиокнопка состояния "Новое"
    CONDITION_RADIO_NEW = (By.CLASS_NAME, "radioUnput_inputActive__eC-HY")
    # Радиокнопка состояния "Б/у"
    CONDITION_RADIO_USED = (By.CLASS_NAME, "radioUnput_inputRegular__FbVbr")
    # Кнопка публикации объявления
    PUBLISH_BUTTON = (By.XPATH, "//button[@type='submit' and contains(text(), 'Опубликовать')]")

# Локаторы для страницы профиля с объявлениями пользователя
class MyProfileLocators:

    # Карточка объявления в списке объявлений пользователя
    AD_CARD = (By.CLASS_NAME, "card")
    