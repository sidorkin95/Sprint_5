from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageLocators, LoginModalLocators, ProfilePageLocators

def test_login_existing_user(driver, registered_user):
    # registered_user фикстура создает пользователя и возвращает его данные
    email = registered_user['email']
    password = registered_user['password']

    # Ожидание и клик по кнопке "Выйти"
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
    
    driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

    # Ожидание и клик по кнопке "Вход и регистрация"
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(
        MainPageLocators.LOGIN_REGISTER_BUTTON))

    driver.find_element(*MainPageLocators.LOGIN_REGISTER_BUTTON).click()

    # Ожидание, заполнение полей ввода на форме авторизации и клик по кнопке "Войти"
    WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(
        LoginModalLocators.EMAIL_INPUT))
    
    driver.find_element(*LoginModalLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*LoginModalLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginModalLocators.LOGIN_BUTTON).click()

    # Ожидание и проверка 'User.'
    user_name = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.USER_NAME))
    
    assert user_name.text =='User.'

    # Ожидание и проверка аватар
    avatar_svg = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.AVATAR_SVG))
    
    assert avatar_svg is not None