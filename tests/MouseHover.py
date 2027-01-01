from time import sleep

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service(r"C:\Users\rames\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.get("https://demoqa.com/menu")
driver.maximize_window()
sleep(2)
menu = driver.find_element(
    By.XPATH, "//a[text()='Main Item 2']"
)
actions = ActionChains(driver)
actions.move_to_element(menu).perform()
sleep(3)

