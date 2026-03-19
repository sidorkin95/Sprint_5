from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import ProfilePageLocators

# Тест успешной регистрации нового пользователя
def test_successful_registration(driver, registered_user, test_email):
    
    # Ожидание появления имени пользователя на странице профиля
    user_name = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.USER_NAME))
    
    # Ожидание появления аватара пользователя на странице профиля
    avatar_svg = WebDriverWait(driver, 10).until(
            expected_conditions.visibility_of_element_located(ProfilePageLocators.AVATAR_SVG))
    
    # Проверка, что отображается правильное имя пользователя
    assert user_name.text =='User.'
    # Проверка, что аватар присутствует на странице
    assert avatar_svg is not None