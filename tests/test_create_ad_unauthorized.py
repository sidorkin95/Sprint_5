from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageLocators, AuthRequiredModalLocators

def test_create_ad_unauthorized(driver):

    # Ожидание и клик по кнопке Разместить объявление (пользователь не авторизован)
    WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(MainPageLocators.POST_AD_BUTTON))
    
    driver.find_element(*MainPageLocators.POST_AD_BUTTON).click()

    # Ожидание заголовка в модальном окне "Чтобы разместить объявление, авторизуйтесь"
    WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(AuthRequiredModalLocators.TITLE))
    
    # Проверка отображения модального окна
    modal_container = driver.find_element(*AuthRequiredModalLocators.MODAL_CONTAINER)
    assert modal_container.is_displayed()

    # Проверка отображения заголовка "Чтобы разместить объявление, авторизуйтесь"
    title = driver.find_element(*AuthRequiredModalLocators.TITLE)
    assert title.text == 'Чтобы разместить объявление, авторизуйтесь'