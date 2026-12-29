from time import sleep
from selenium import webdriver

driver = webdriver.Chrome()
driver.get("http://admin:admin@the-internet.herokuapp.com/basic_auth")
driver.maximize_window()
sleep(2)