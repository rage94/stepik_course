import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestRegistration(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Chrome()

    def tearDown(self):
        time.sleep(5)
        self.browser.quit()

    def test_registration1(self):
        link = "http://suninjuly.github.io/registration1.html"
        self.browser.get(link)
        input1 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your first name"]')
        input1.send_keys("Ivan")
        input2 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your last name"]')
        input2.send_keys("Ivan")
        input3 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your email"]')
        input3.send_keys("sosal@jopu.com")
        input4 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your phone:"]')
        input4.send_keys("2281488")
        input5 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your address:"]')
        input5.send_keys("Russia")
        button = self.browser.find_element(By.XPATH, '//*[@type="submit"]')
        button.click()

        # # Отправляем заполненную форму
        # button = browser.find_element(By.CSS_SELECTOR, "button.btn")
        # button.click()

        # Проверяем, что смогли зарегистрироваться
        # ждем загрузки страницы
        time.sleep(1)

        # находим элемент, содержащий текст
        welcome_text_elt = self.browser.find_element(By.TAG_NAME, "h1")
        # записываем в переменную welcome_text текст из элемента welcome_text_elt
        welcome_text = welcome_text_elt.text

        # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта
        self.assertEqual(
            "Congratulations! You have successfully registered!",
            welcome_text,
            "Текст после регистрации не совпадает с ожидаемым",
        )

    def test_registration2(self):
        link = "http://suninjuly.github.io/registration2.html"
        self.browser.get(link)
        input1 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your first name"]')
        input1.send_keys("Ivan")
        input2 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your last name"]')
        input2.send_keys("Ivan")
        input3 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your email"]')
        input3.send_keys("sosal@jopu.com")
        input4 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your phone:"]')
        input4.send_keys("2281488")
        input5 = self.browser.find_element(By.XPATH, '//*[@placeholder="Input your address:"]')
        input5.send_keys("Russia")
        button = self.browser.find_element(By.XPATH, '//*[@type="submit"]')
        button.click()

        # # Отправляем заполненную форму
        # button = browser.find_element(By.CSS_SELECTOR, "button.btn")
        # button.click()

        # Проверяем, что смогли зарегистрироваться
        # ждем загрузки страницы
        time.sleep(1)

        # находим элемент, содержащий текст
        welcome_text_elt = self.browser.find_element(By.TAG_NAME, "h1")
        # записываем в переменную welcome_text текст из элемента welcome_text_elt
        welcome_text = welcome_text_elt.text

        # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта
        self.assertEqual(
            "Congratulations! You have successfully registered!",
            welcome_text,
            "Текст после регистрации не совпадает с ожидаемым",
        )


if __name__ == "__main__":
    unittest.main()