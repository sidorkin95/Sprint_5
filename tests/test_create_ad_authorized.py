from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageLocators, ProfilePageLocators, AuthRequiredModalLocators, CreateAdLocators, MyProfileLocators
import time
def test_create_ad_authorized(driver, registered_user):

    # registered_user фикстура создает пользователя и возвращает его данные
    email = registered_user['email']
    password = registered_user['password']

    # Ожидание и клик по кнопке "Выйти"
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(ProfilePageLocators.LOGOUT_BUTTON))
    
    driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()

    # Ожидание и клик по кнопке Разместить объявление (пользователь не авторизован)
    WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON))
    
    driver.find_element(*MainPageLocators.POST_AD_BUTTON).click()

    # Ожидание и клик по кнопке "Войти" в модальном окне "Чтобы разместить объявление, авторизуйтесь"
    WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(AuthRequiredModalLocators.EMAIL_INPUT))
    
    driver.find_element(*AuthRequiredModalLocators.EMAIL_INPUT).send_keys(email)
    driver.find_element(*AuthRequiredModalLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*AuthRequiredModalLocators.LOGIN_BUTTON).click()

    # Ожидание и клик по кнопке "Разместить объявление" (пользователь авторизован)
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(ProfilePageLocators.AVATAR_SVG))
    
    driver.find_element(*ProfilePageLocators.POST_AD_BUTTON).click()

    # Ожидание поля "Название"
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(CreateAdLocators.TITLE_INPUT))
    # Заполнение поля "Название"
    driver.find_element(*CreateAdLocators.TITLE_INPUT).send_keys('Объявление спринт 5')

    # Клик по выпадающему списку категорий
    driver.find_element(*CreateAdLocators.DROPDOWN_BUTTON_CATEGORY).click()
    # Ожидание выпадающего списка категорий
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(CreateAdLocators.TECHNOLOGY_BY_CLASS))
    # Выбор категории из выпадающего списка
    driver.find_element(*CreateAdLocators.TECHNOLOGY_BY_CLASS).click()

    # Клик по выпадающему списку с городами
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(CreateAdLocators.DROPDOWN_BUTTON_CITY))
    driver.find_element(*CreateAdLocators.DROPDOWN_BUTTON_CITY).click()

    # Ожидание выпадающего списка с городами
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(CreateAdLocators.CITY_LIST))

    saint_petersburg = driver.find_element(*CreateAdLocators.SAINT_PETERSBURG)
    driver.execute_script("arguments[0].click();", saint_petersburg)

    # Ожидание радиокнопки
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(CreateAdLocators.CONDITION_RADIO_NEW))
    # Клик по радиокнопке "Б/У"
    driver.find_element(*CreateAdLocators.CONDITION_RADIO_USED).click()

    # Заполнение поля "Описание товара"
    driver.find_element(*CreateAdLocators.DESCRIPTION_INPUT_BY_XPATH).send_keys('Для проверки проекта')

    # Скролл до поля "Стоимость" и ввод данных
    element = driver.find_element(*CreateAdLocators.PRICE_INPUT_BY_XPATH)
    driver.execute_script("arguments[0].scrollIntoView();", element)
    driver.find_element(*CreateAdLocators.PRICE_INPUT_BY_XPATH).send_keys(10000)

    # Скролл до кнопки "Опубликовать" и клик по ней
    button = driver.find_element(*CreateAdLocators.PUBLISH_BUTTON)
    driver.execute_script("arguments[0].scrollIntoView();", button)
    driver.find_element(*CreateAdLocators.PUBLISH_BUTTON).click()

    # Скролл до кнопки профиля и клик 
    profile = driver.find_element(*ProfilePageLocators.AVATAR_SVG)
    driver.execute_script("arguments[0].scrollIntoView();", profile)
    driver.find_element(*ProfilePageLocators.AVATAR_SVG).click()

    # Ожидание объявления
    WebDriverWait(driver, 10).until(
        expected_conditions.visibility_of_element_located(MyProfileLocators.AD_CARD))
    
    ad_card = driver.find_element(*MyProfileLocators.AD_CARD)
    driver.execute_script("arguments[0].scrollIntoView();", ad_card)

    assert ad_card.is_displayed()
