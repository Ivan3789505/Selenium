from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture
def browser():
    # Запускаем браузер перед тестом
    browser = webdriver.Chrome()
    yield browser
    # Этот код выполнится после теста — даже если тест упал
    browser.quit()


@pytest.fixture
def wait(browser):
    return WebDriverWait(browser, 10)


def fill_form(browser, first_name, last_name, email):
    input1 = browser.find_element(By.CSS_SELECTOR, ".first[required]")
    input1.send_keys(first_name)

    input2 = browser.find_element(By.CSS_SELECTOR, ".second[required]")
    input2.send_keys(last_name)

    input3 = browser.find_element(By.CSS_SELECTOR, ".third[required]")
    input3.send_keys(email)

    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()


def check_success_message(wait):
    welcome_text_elt = wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "h1"))
    )
    welcome_text = welcome_text_elt.text
    expected_text = "Congratulations! You have successfully registered!"
    assert welcome_text == expected_text, (
        f"Сообщение не совпадает: ожидали '{expected_text}', "
        f"получили '{welcome_text}'"
    )


def test_inp1(browser, wait):
    browser.get("http://suninjuly.github.io/registration1.html")
    fill_form(browser, "Иван", "Петров", "petrov@mail.ru")
    check_success_message(wait)


def test_inp2(browser, wait):
    browser.get("http://suninjuly.github.io/registration2.html")
    fill_form(browser, "Иван", "Петров", "petrov@mail.ru")
    check_success_message(wait)