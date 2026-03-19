from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageLocators, LoginModalLocators, RegistrationModalLocators

def test_registration_invalid_email(driver):

    password = "RAPtor1234!"
    email = "soloviev.yandex"

    # Ожидание и клик по кнопке "Вход и регистрация"
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(
        MainPageLocators.LOGIN_REGISTER_BUTTON))
    
    driver.find_element(*MainPageLocators.LOGIN_REGISTER_BUTTON).click()
    
    # Ожидание и клик по кнопке "Нет аккаунта"
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(
        LoginModalLocators.NO_ACCOUNT_BUTTON))
    
    driver.find_element(*LoginModalLocators.NO_ACCOUNT_BUTTON).click()

    # Заполнение формы регистрации с некорректным email
    driver.find_element(*RegistrationModalLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()

    # Ожидание и проверка текста ошибки
    error_text = WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(RegistrationModalLocators.ERROR_TEXT))

    assert error_text.text == 'Ошибка'

    # Проверка видимости контейнера с ошибкой
    error_container_css = driver.find_element(*RegistrationModalLocators.ERROR_CONTAINER_CSS)

    assert error_container_css.is_displayed()
