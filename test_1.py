import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    time.sleep(5)
    driver.quit()


class TestRegistration:
    def test_registration1(self, browser):
        link = "http://suninjuly.github.io/registration1.html"
        browser.get(link)

        browser.find_element(By.XPATH, '//*[@placeholder="Input your first name"]').send_keys("Ivan")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your last name"]').send_keys("Ivan")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your email"]').send_keys("ivan@example.com")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your phone:"]').send_keys("2281488")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your address:"]').send_keys("Russia")

        browser.find_element(By.XPATH, '//*[@type="submit"]').click()

        time.sleep(1)
        welcome_text = browser.find_element(By.TAG_NAME, "h1").text

        assert "Congratulations! You have successfully registered!" == welcome_text, (
            "Текст после регистрации не совпадает с ожидаемым"
        )

    def test_registration2(self, browser):
        link = "http://suninjuly.github.io/registration2.html"
        browser.get(link)

        browser.find_element(By.XPATH, '//*[@placeholder="Input your first name"]').send_keys("Ivan")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your last name"]').send_keys("Ivan")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your email"]').send_keys("ivan@example.com")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your phone:"]').send_keys("2281488")
        browser.find_element(By.XPATH, '//*[@placeholder="Input your address:"]').send_keys("Russia")

        browser.find_element(By.XPATH, '//*[@type="submit"]').click()

        time.sleep(1)
        welcome_text = browser.find_element(By.TAG_NAME, "h1").text

        assert "Congratulations! You have successfully registered!" == welcome_text, (
            "Текст после регистрации не совпадает с ожидаемым"
        )

    if __name__ == "__main__":
        pytest.main()
