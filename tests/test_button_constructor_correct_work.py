from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def test_button_constructor_correct_work():
    driver = webdriver.Chrome()
    driver.get("https://stellarburgers.nomoreparties.site/")

    # Найди кнопку "Войти" и кликни по ней
    driver.find_element(By.XPATH, "//a[@href='/account']").click()

    # Добавь явное ожидание для загрузки страницы
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//label[text()='Email']/following-sibling::input")))

    # Найди кнопку "Войти" и кликни по ней
    driver.find_element(By.XPATH, "//a[@href='/register']").click()

    # Добавь явное ожидание для загрузки страницы
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//label[text()='Email']/following-sibling::input")))

    driver.find_element(By.XPATH,"//a[@href='/login']").click()

    # Добавь явное ожидание для загрузки страницы
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.XPATH, "//label[text()='Email']/following-sibling::input")))

    # Найди поле "login" и заполни его
    email = driver.find_element(By.XPATH, "//label[text()='Email']/following-sibling::input").send_keys("meowmeow@ya.ru")

    # Найди поле "Пароль" и заполни его
    password = driver.find_element(By.XPATH,"//label[text()='Пароль']/following-sibling::input").send_keys("meow105")

    driver.find_element(By.XPATH,".//button[text()='Войти']").click()

    # Найди кнопку "Войти" и кликни по ней
    driver.find_element(By.XPATH, "//a[@href='/account']").click()

    # Найди кнопку "конструктор" и кликни по ней
    driver.find_element(By.XPATH, "//p[text()='Конструктор']").click()
    driver.quit()
