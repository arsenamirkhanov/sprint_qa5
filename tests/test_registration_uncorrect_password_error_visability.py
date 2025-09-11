from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC  # Правильный импорт

def test_registration_uncorrect_password_error_visability():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.nomoreparties.site/")

    # Найди кнопку "Войти" и кликни по ней
    driver.find_element(By.XPATH, ".//div/main/section[2]/div/button").click()

    # Добавь явное ожидание для загрузки страницы
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".Auth_link__1fOlj"))
    )

    # Найди кнопку "Регистрация" и кликни по ней
    driver.find_element(By.CSS_SELECTOR, ".Auth_link__1fOlj").click()

    # Добавь явное ожидание для загрузки страницы регистрации
    WebDriverWait(driver, 3).until(
        EC.visibility_of_element_located((By.XPATH, "//label[text()='Имя']/following-sibling::input"))
    )

    # Найди поле "Name" и заполни его
    name = driver.find_element(By.XPATH, "//label[text()='Имя']/following-sibling::input")
    name.send_keys("FFFFFFF")

    # Найди поле "Email" и заполни его
    email = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input")
    email.send_keys("123567890@ya.ru")

    # Найди поле "Пароль" и заполни его
    password = driver.find_element(By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    password.send_keys("126")

    # Нажми кнопку "Зарегистрироваться"
    driver.find_element(By.XPATH, ".//button[text()='Зарегистрироваться']").click()

    # Ожидаем появления сообщения об ошибке
    error_element = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")))
    driver.quit()