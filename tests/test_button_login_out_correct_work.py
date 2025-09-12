def test_button_lc_correct_work():
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support import expected_conditions
    from selenium.webdriver.support.wait import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC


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

    # Ждем, пока не загрузится главная страница после авторизации, например, по наличию кнопки "Оформить заказ"
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//button[contains(text(), 'Оформить заказ')]"))
    )

    # Затем переходим в личный кабинет
    personal_account_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/account']"))
    )
    personal_account_button.click()

    # Ждем загрузки личного кабинета
    WebDriverWait(driver, 10).until(
        EC.url_contains("/account")
    )

    # Ждем появления кнопки "Выход" в личном кабинете
    logout_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Выход']"))
    )

    # Кликаем кнопку "Выход"
    logout_button.click()
    driver.quit()

