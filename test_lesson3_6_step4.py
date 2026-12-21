from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# открыть в Chrome урок по ссылке https://stepik.org/lesson/236895/step/1
# авторизоваться со своими логином и паролем 
# дождаться того, что поп-апа с авторизацией больше нет



def test_open():
    try:
        browser = webdriver.Chrome()
        browser.get("https://stepik.org/lesson/236895/step/1")

        # time.sleep(10)

         # Ждём, пока кнопка «Войти» станет кликабельной (до 10 секунд)
        button = WebDriverWait(browser, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/lesson/236895/step/1?auth=login']"))
        )
        button.click()

        # Находим кнопку Войти
        # button = browser.find_element(By.CSS_SELECTOR, "a[href='/lesson/236895/step/1?auth=login']")
        # button.click()

        # Находим поле "email"
        input_email = browser.find_element(By.CSS_SELECTOR, "[id='id_login_email']")
        input_email.send_keys("******@mail.ru")

        # Находим поле «Password» 
        input_pas = browser.find_element(By.CSS_SELECTOR, "[id='id_login_password']")
        input_pas.send_keys("*****")

        # Находим кнопку отправки формы
        button_elm = browser.find_element(By.CSS_SELECTOR, "[type='submit']")
        button_elm.click()

        # Ждём, пока поп-ап авторизации исчезнет
        WebDriverWait(browser, 10).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".modal-dialog-block"))
        )

    finally: 
        browser.quit()









