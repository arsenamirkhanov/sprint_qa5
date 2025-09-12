from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def test_tabs_navigation():
    """Проверка перехода по вкладкам конструктора бургеров"""
    # Настройка драйвера
    driver = webdriver.Chrome()
    driver.maximize_window()  # Максимизируем окно браузера
    driver.get("https://stellarburgers.nomoreparties.site/")
    wait = WebDriverWait(driver, 10)

    try:
        # Даем время для полной загрузки страницы
        time.sleep(2)

        # Список вкладок для проверки
        tabs = ["Булки", "Соусы", "Начинки", "Булки"]

        for tab_name in tabs:
            # Находим вкладку
            tab = wait.until(
                EC.presence_of_element_located((By.XPATH, f"//span[text()='{tab_name}']/parent::div"))
            )

            # Прокручиваем к элементу, чтобы он был виден
            driver.execute_script("arguments[0].scrollIntoView(true);", tab)
            time.sleep(0.5)

            # Кликаем на вкладку с помощью JavaScript (обходит проблему перекрытия)
            driver.execute_script("arguments[0].click();", tab)

            # Ждем, пока активируется вкладка
            time.sleep(1)

            # Проверяем, что отображается соответствующий раздел
            section_header = wait.until(
                EC.visibility_of_element_located((By.XPATH, f"//h2[text()='{tab_name}']"))
            )
            assert section_header.is_displayed(), f"Раздел '{tab_name}' не отображается"

    finally:
        # Закрываем браузер после теста
        driver.quit()