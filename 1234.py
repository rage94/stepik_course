# #step 4
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# #
# link = "http://suninjuly.github.io/find_xpath_form"
#
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     input1 = browser.find_element(By.TAG_NAME, 'input')
#     input1.send_keys("Ivan")
#     input2 = browser.find_element(By.NAME, 'last_name')
#     input2.send_keys("Petrov")
#     input3 = browser.find_element(By.CLASS_NAME, 'city')
#     input3.send_keys("Smolensk")
#     input4 = browser.find_element(By.ID, "country")
#     input4.send_keys("Russia")
#     button = browser.find_element(By.XPATH, '//*[@type="submit"]')
#     button.click()
#
# finally:
#     # успеваем скопировать код за 30 секунд
#     time.sleep(10)
#     # закрываем браузер после всех манипуляций
#     browser.quit()

# не забываем оставить пустую строку в конце файла

# step5
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math
#
# link = "http://suninjuly.github.io/find_link_text"
# link2 = str(math.ceil(math.pow(math.pi, math.e)*10000))
#
# try:
#     browser = webdriver.Chrome()
#     browser.get(link)
#     browser.find_element(By.LINK_TEXT, link2).click()
#
#     input1 = browser.find_element(By.TAG_NAME, 'input')
#     input1.send_keys("Ivan")
#     input2 = browser.find_element(By.NAME, 'last_name')
#     input2.send_keys("Petrov")
#     input3 = browser.find_element(By.CLASS_NAME, 'city')
#     input3.send_keys("Smolensk")
#     input4 = browser.find_element(By.ID, "country")
#     input4.send_keys("Russia")
#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     button.click()
#
# finally:
#     # успеваем скопировать код за 30 секунд
#     time.sleep(10)
#     # закрываем браузер после всех манипуляций
#     browser.quit()
#
# # не забываем оставить пустую строку в конце файла

# step 7
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
#
# try:
#     browser = webdriver.Chrome()
#     browser.get("http://suninjuly.github.io/huge_form.html")
#     elements = browser.find_elements(By.TAG_NAME, 'input')
#     for element in elements:
#         element.send_keys("Мой ответ")
#
#     button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     button.click()
#
# finally:
#     # успеваем скопировать код за 30 секунд
#     time.sleep(10)
#     # закрываем браузер после всех манипуляций
#     browser.quit()
#
# # не забываем оставить пустую строку в конце файла

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
#
# with webdriver.Chrome() as browser:
#     link = "http://suninjuly.github.io/registration1.html"
#     browser.get(link)
#
#     # Ваш код, который заполняет обязательные поля
#
#     input1 = browser.find_element(By.XPATH, '//*[@placeholder="Input your first name"]')
#     input1.send_keys("Ivan")
#     input2 = browser.find_element(By.XPATH, '//*[@placeholder="Input your last name"]')
#     input2.send_keys("Ivan")
#     input3 = browser.find_element(By.XPATH, '//*[@placeholder="Input your email"]')
#     input3.send_keys("sosal@jopu.com")
#     input4 = browser.find_element(By.XPATH, '//*[@placeholder="Input your phone:"]')
#     input4.send_keys("2281488")
#     input5 = browser.find_element(By.XPATH, '//*[@placeholder="Input your address:"]')
#     input5.send_keys("Russia")
#     button = browser.find_element(By.XPATH, '//*[@type="submit"]')
#     button.click()
#
#     # # Отправляем заполненную форму
#     # button = browser.find_element(By.CSS_SELECTOR, "button.btn")
#     # button.click()
#
#     # Проверяем, что смогли зарегистрироваться
#     # ждем загрузки страницы
#     time.sleep(1)
#
#     # находим элемент, содержащий текст
#     welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
#     # записываем в переменную welcome_text текст из элемента welcome_text_elt
#     welcome_text = welcome_text_elt.text
#
#     # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта
#     assert "Congratulations! You have successfully registered!" == welcome_text
#

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
#
# try:
#     link = "https://suninjuly.github.io/registration2.html"
#     browser = webdriver.Chrome()
#     browser.get(link)
#
#     # Ваш код, который заполняет обязательные поля
#     input1 = browser.find_element(By.XPATH, '//*[@placeholder="Input your name"]')
#     input1.send_keys("Ivan")
#     input2 = browser.find_element(By.XPATH, '//*[@placeholder="Input your email"]')
#     input2.send_keys("sosal@jopu.com")
#     input3 = browser.find_element(By.XPATH, '//*[@placeholder="Input your phone"]')
#     input3.send_keys("2281488")
#     input4 = browser.find_element(By.XPATH, '//*[@placeholder="Input your address"]')
#     input4.send_keys("Russia")
#     button = browser.find_element(By.XPATH, '//*[@type="submit"]')
#     button.click()
#
#     # Проверяем, что смогли зарегистрироваться
#     # ждем загрузки страницы
#     time.sleep(1)
#
#     # находим элемент, содержащий текст
#     welcome_text_elt = browser.find_element(By.TAG_NAME, "h1")
#     # записываем в переменную welcome_text текст из элемента welcome_text_elt
#     welcome_text = welcome_text_elt.text
#
#     # с помощью assert проверяем, что ожидаемый текст совпадает с текстом на странице сайта
#     assert "Congratulations! You have successfully registered!" == welcome_text
#
# finally:
#     # ожидание чтобы визуально оценить результаты прохождения скрипта
#     time.sleep(5)
#     # закрываем браузер после всех манипуляций
#     browser.quit()

# step 2.1.5
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math
#
#
# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))
#
#
# try:
#     link = 'https://suninjuly.github.io/math.html'
#     browser = webdriver.Chrome()
#     browser.get(link)
#     x_element = browser.find_element(By.ID, 'input_value')
#     x = x_element.text
#     input1 = browser.find_element(By.ID, 'answer')
#     input1.send_keys(calc(x))
#     checkbox = browser.find_element(By.ID,'robotCheckbox').click()
#     radiobutton = browser.find_element(By.ID, 'robotsRule').click()
#     submit = browser.find_element(By.XPATH, '//*[@type="submit"]').click()
#
#
#
# finally:
#     #     # ожидание чтобы визуально оценить результаты прохождения скрипта
#     time.sleep(5)
#     #     # закрываем браузер после всех манипуляций
# browser.quit()

# #step 2.1.6
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math
#
#
# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))
#
#
# try:
#     link = 'http://suninjuly.github.io/get_attribute.html'
#     browser = webdriver.Chrome()
#     browser.get(link)
#     x = browser.find_element(By.ID, 'treasure').get_attribute("valuex")
#     input1 = browser.find_element(By.ID, 'answer')
#     input1.send_keys(calc(x))
#     checkbox = browser.find_element(By.ID,'robotCheckbox').click()
#     radiobutton = browser.find_element(By.ID, 'robotsRule').click()
#     submit = browser.find_element(By.XPATH, '//*[@type="submit"]').click()
#
#
#
# finally:
#     #     # ожидание чтобы визуально оценить результаты прохождения скрипта
#     time.sleep(5)
#     #     # закрываем браузер после всех манипуляций
# browser.quit()

# #step 2.2.3
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select
# import time
#
# link = 'https://suninjuly.github.io/selects1.html'
#
# with webdriver.Chrome() as browser:
#     browser.get(link)
#     x = int(browser.find_element(By.ID, 'num1').text)
#     y = int(browser.find_element(By.ID, 'num2').text)
#     z = str(x+y)
#     select = Select(browser.find_element(By.TAG_NAME, "select"))
#     select.select_by_value(z)
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#
#     # ожидание чтобы визуально оценить результаты прохождения скрипта
#     time.sleep(5)

# step 2.2.6
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math
#
# link = 'https://SunInJuly.github.io/execute_script.html'
#
# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))
#
#
# with webdriver.Chrome() as browser:
#
#     browser.get(link)
#     x = browser.find_element(By.ID, 'input_value').text
#     input1 = browser.find_element(By.ID, 'answer')
#     input1.send_keys(calc(x))
#     checkbox = browser.find_element(By.ID, 'robotCheckbox').click()
#     radiobutton = browser.find_element(By.ID, 'robotsRule')
#     browser.execute_script("return arguments[0].scrollIntoView(true);", radiobutton)
#     radiobutton.click()
#     submit = browser.find_element(By.CSS_SELECTOR, '[type="submit"]')
#     browser.execute_script("return arguments[0].scrollIntoView(true);", submit)
#     submit.click()
#
#     # ожидание чтобы визуально оценить результаты прохождения скрипта
#     time.sleep(5)

# # step 2.2.8
# import os
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
#
#
# with webdriver.Chrome() as browser:
#     browser.get('https://suninjuly.github.io/file_input.html')
#     browser.find_element(By.NAME, 'firstname').send_keys("Leon")
#     browser.find_element(By.NAME, 'lastname').send_keys("Kennedy")
#     browser.find_element(By.NAME, 'email').send_keys("umbrella@biohazard.com")
#     current_dir = os.path.abspath(os.path.dirname(__file__))
#     file_path = os.path.join(current_dir, 'file.txt')
#     browser.find_element(By.NAME, 'file').send_keys(file_path)
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#
#     #i sleep
#     time.sleep(5)

# # step 2.3.4
# import os
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math
#
# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))
#
#
# with webdriver.Chrome() as browser:
#     browser.get('http://suninjuly.github.io/alert_accept.html')
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#     browser.switch_to.alert.accept()
#     x = browser.find_element(By.ID, 'input_value').text
#     input1 = browser.find_element(By.ID, 'answer')
#     input1.send_keys(calc(x))
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#
#     #i sleep
#     time.sleep(5)

# # step 2.3.4
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time
# import math
#
# def calc(x):
#     return str(math.log(abs(12 * math.sin(int(x)))))
#
#
# with webdriver.Chrome() as browser:
#     browser.get('http://suninjuly.github.io/redirect_accept.html')
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#     browser.switch_to.window(browser.window_handles[1])
#     x = browser.find_element(By.ID, 'input_value').text
#     input1 = browser.find_element(By.ID, 'answer')
#     input1.send_keys(calc(x))
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#
#     #i sleep
#     time.sleep(5)

# #step 2.4.8
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time
# import math
#
# def calc(x):
#      return str(math.log(abs(12 * math.sin(int(x)))))
#
# with webdriver.Chrome() as browser:
#     browser.get('http://suninjuly.github.io/explicit_wait2.html')
#     WebDriverWait(browser, 5).until(
#         EC.text_to_be_present_in_element((By.ID, 'price'), '$100')
#     )
#     browser.find_element(By.ID, 'book').click()
#     x = browser.find_element(By.ID, 'input_value').text
#     browser.find_element(By.ID, 'answer').send_keys(calc(x))
#     browser.find_element(By.CSS_SELECTOR, '[type="submit"]').click()
#
#     # i sleep
#     time.sleep(5)


