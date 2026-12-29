from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()

# opens alert window
driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
sleep(2)

alertwindow= driver.switch_to.alert
print(alertwindow.text)
alertwindow.send_keys("Hello")
alertwindow.accept()    # close alert window by accepting
# alertwindow.dismiss()   # close alert window by cancel button
sleep(2)
