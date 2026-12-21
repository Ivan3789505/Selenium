from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class TestInp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.browser = webdriver.Chrome()
        cls.wait = WebDriverWait(cls.browser, 10)

    @classmethod
    def tearDownClass(cls):
        if cls.browser:
            cls.browser.quit()

    def fill_form(self, first_name, last_name, email):
        # Заполняем обязательные поля
        input1 = self.browser.find_element(By.CSS_SELECTOR, ".first[required]")
        input1.send_keys(first_name)

        input2 = self.browser.find_element(By.CSS_SELECTOR, ".second[required]")
        input2.send_keys(last_name)

        input3 = self.browser.find_element(By.CSS_SELECTOR, ".third[required]")
        input3.send_keys(email)

        # Отправляем форму
        button = self.browser.find_element(By.CSS_SELECTOR, "button.btn")
        button.click()

    def check_success_message(self):
        # Ждём появления заголовка с сообщением об успехе
        welcome_text_elt = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        welcome_text = welcome_text_elt.text
        expected_text = "Congratulations! You have successfully registered!"
        self.assertEqual(expected_text, welcome_text, "Сообщение об успешной регистрации не совпадает")

    def test_inp1(self):
        link = "http://suninjuly.github.io/registration1.html"
        self.browser.get(link)
        self.fill_form("Иван", "Петров", "petrov@mail.ru")
        self.check_success_message()

    def test_inp2(self):
        link = "http://suninjuly.github.io/registration2.html"
        self.browser.get(link)
        self.fill_form("Иван", "Петров", "petrov@mail.ru")
        self.check_success_message()

if __name__ == "__main__":
    unittest.main()