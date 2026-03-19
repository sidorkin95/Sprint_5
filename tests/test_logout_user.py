from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import ProfilePageLocators, MainPageLocators

def test_logout_user(driver, registered_user):

    # Ожидание и клик по кнопке "Выйти"
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
    
    driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

    # Ожидание кнопки "Вход и регистрация"
    login_register_button = WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(MainPageLocators.LOGIN_REGISTER_BUTTON))
    assert login_register_button.is_displayed()
 