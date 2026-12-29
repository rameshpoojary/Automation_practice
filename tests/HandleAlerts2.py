from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://mypage.rediff.com/login/dologin")
driver.maximize_window()

# opens alert window
driver.find_element(By.XPATH, "//input[@id='btnLogin']").click()
sleep(2)
driver.switch_to.alert.accept()
sleep(2)
driver.close()


