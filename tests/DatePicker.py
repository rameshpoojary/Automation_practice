from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

serv_obj = Service(r"C:\Users\rames\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()  # maximize windo

driver.switch_to.frame(0)
# driver.find_element(By.XPATH, "//*[@id='datepicker']").send_keys("12/31/2026")  # mm/dd/yyy
sleep(2)
year= "2027"
month= "March"
date= "5"
# open date picker
driver.find_element(By.XPATH, "//*[@id='datepicker']").click()

while True:
    mon=driver.find_element(By.XPATH, "//span[@class='ui-datepicker-month']").text
    yr=driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text

    if mon==month and yr==year:
        break
    else:
        driver.find_element(By.XPATH, "//span[@class='ui-icon ui-icon-circle-triangle-e']").click()
sleep(2)
# select data
dates=driver.find_elements(By.XPATH, "//div[@id='ui-datepicker-div']//table/tbody/tr/td/a")
for ele in dates:
    if ele.text==date:
        ele.click()
        break
sleep(3)
