import pytest
import math
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

LINKS = [
    "https://stepik.org/lesson/236895/step/1",
    "https://stepik.org/lesson/236896/step/1",
    "https://stepik.org/lesson/236897/step/1",
    "https://stepik.org/lesson/236898/step/1",
    "https://stepik.org/lesson/236899/step/1",
    "https://stepik.org/lesson/236903/step/1",
    "https://stepik.org/lesson/236904/step/1",
    "https://stepik.org/lesson/236905/step/1",
]


@pytest.mark.parametrize("link", LINKS)
def test_correct_feedback(link):
    browser = webdriver.Chrome()
    wait = WebDriverWait(browser, 15)
    try:
        browser.get(link)

        # 1. Авторизация
        button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='?auth=login']")) # href="/lesson/236895/step/1?auth=login"
        )
        button.click()

        email = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#id_login_email")) #"[id='id_login_email']"
        )
        email.clear()
        email.send_keys("3789505@mail.ru")

        password = browser.find_element(By.CSS_SELECTOR, "#id_login_password") # "[id='id_login_password']"
        password.clear()
        password.send_keys("******")

        browser.find_element(By.CSS_SELECTOR, "[type='submit']").click()

        # 2. Ждём, пока поп-ап авторизации исчезнет
        wait.until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal-dialog-block"))
        )

        # 3. Поле должно быть пустым перед вводом
        textarea = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "textarea"))
        )
        textarea.clear()
        textarea.send_keys(str(math.log(int(time.time()))))

        time.sleep(5)

        # 4. Отправляем ответ
        browser.find_element(By.CSS_SELECTOR, ".attempt-wrapper-button").click()

        time.sleep(5)

        # 5. Ждём опциональный фидбек и проверяем текст
        feedback = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "smart-hints__hint"))
        ).text
        assert feedback == "Correct!", (
            f"Ожидался фидбек 'Correct!', получено: '{feedback}' — кусочек послания!"
        )
    finally:
        browser.quit()