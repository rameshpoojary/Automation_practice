from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-table/")
driver.maximize_window()

dropdown= driver.find_element(By.XPATH, "//select[@id='sortBy']")
dropdownsort= Select(dropdown)

dropdownsort.select_by_value("col_course")
sleep(2)
dropdownsort.select_by_index(3)
sleep(2)
dropdownsort.select_by_visible_text("Enrollments")
sleep(3)

