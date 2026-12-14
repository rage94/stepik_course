import pytest
from selenium import webdriver
import time


@pytest.fixture(scope='class')
def browser():
    driver = webdriver.Chrome()
    yield driver
    # то что выполнится по окончании теста
    time.sleep(5)
    driver.quit()