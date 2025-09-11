from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def test_registration_correct_password():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.nomoreparties.site/")

    # Найди кнопку "Войти" и кликни по ней
    driver.find_element(By.XPATH,".//div/main/section[2]/div/button").click()

    # Добавь явное ожидание для загрузки страницы
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR,".Auth_link__1fOlj")))

    # Найди кнопку "Регистрация" и кликни по ней
    driver.find_element(By.CSS_SELECTOR,".Auth_link__1fOlj").click()

    # Добавь явное ожидание для загрузки страницы
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR,".Auth_link__1fOlj")))

    # Найди поле "Name" и заполни его
    name = driver.find_element( By.XPATH,"//label[text()='Имя']/following-sibling::input").send_keys("FFFFFFF")

    # Найди поле "Email" и заполни его
    email = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input").send_keys("123@ya.ru")

    # Найди поле "Пароль" и заполни его
    password = driver.find_element(By.XPATH,"//label[text()='Пароль']/following-sibling::input").send_keys("123456")

    driver.find_element(By.XPATH,".//button[text()='Зарегистрироваться']").click()
    driver.quit()
