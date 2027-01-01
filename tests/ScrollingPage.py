from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/")

# 1. Scroll down the page
driver.execute_script("window.scrollTo(0, 100)")
sleep(2)
value= driver.execute_script("return window.pageYOffset;")
print(value)
sleep(2)

# 2. Scroll to a particular element
element = driver.find_element(By.XPATH, "//h5[text()='Forms']")
driver.execute_script("arguments[0].scrollIntoView();", element)
sleep(3)

# 3. Scroll to the top of the page
driver.execute_script("window.scrollTo(0, 0)")
sleep(2)

# 4. Scroll to the bottom of the page
driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
sleep(2)


driver.quit()
