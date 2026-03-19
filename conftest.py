import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageLocators, LoginModalLocators, RegistrationModalLocators, ProfilePageLocators
from faker import Faker
fake = Faker()

# Фикстура для инициализации и закрытия веб-драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://qa-desk.stand.praktikum-services.ru/")
    yield driver
    driver.quit()

# Фикстура для генерации уникального email-адреса
@pytest.fixture
def test_email():
    return fake.email()

# Фикстура для создания зарегистрированного пользователя
@pytest.fixture
def registered_user(driver, test_email):
    password = "RAPtor1234!"
    
    # Ожидание появления кнопки "Вход и регистрация" на главной странице
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_REGISTER_BUTTON))
    
    # Клик по кнопке открытия модального окна входа
    driver.find_element(*MainPageLocators.LOGIN_REGISTER_BUTTON).click()
    
    # Ожидание загрузки кнопки перехода к регистрации
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(LoginModalLocators.NO_ACCOUNT_BUTTON))
    
    # Переход к форме регистрации
    driver.find_element(*LoginModalLocators.NO_ACCOUNT_BUTTON).click()

    # Заполнение формы регистрации
    driver.find_element(*RegistrationModalLocators.EMAIL_INPUT).send_keys(test_email)    
    driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)

    # Отправка формы создания аккаунта
    driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
    # Возврат данных созданного пользователя
    return {"email": test_email, "password": password}
