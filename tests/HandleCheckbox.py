import time
from time import sleep

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.qa-practice.com/elements/checkbox/mult_checkbox")
driver.maximize_window()

# 1) select specific checkbox
# driver.find_element(By.XPATH, "//input[@id='monday']").click()

# 2) select all the checkboxes
checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")
print(len(checkboxes))  # 3
print(checkboxes)



# Approach 1
# for i in range(len(checkboxes)):
#     checkboxes[i].click()

# Approach 2
for checkbox in checkboxes:
    checkbox.click()

# 3) select multiple checkboxes by choice
# for checkbox in checkboxes:
#     weekname = checkbox.get_attribute('id')
#     if weekname == 'monday' or weekname == 'sunday':
#         checkbox.click()

# 4) select last 2 checkboxes
# range(5, 7) --> 5, 6
# totalnumberofelements - 2 = starting index
# for i in range(len(checkboxes) - 2, len(checkboxes)):
#     checkboxes[i].click()

# 5) select first 2 checkboxes
# for i in range(len(checkboxes)):
#     if i < 2:
#         checkboxes[i].click()
sleep(5)
# 6) clearing all the check boxes
for checkbox in checkboxes:
    if checkbox.is_selected():
        checkbox.click()
sleep(3)

driver.quit()