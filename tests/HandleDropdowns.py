from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.globalsqa.com/demo-site/select-dropdown-menu/")
driver.maximize_window()

wait=WebDriverWait(driver,10)

# Locate country dropdown using XPath
drpelement = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//div[@rel-title='Select Country']//select")
        ))
# Create Select object
drpcountry= Select(drpelement)

# Capture all options and print them
alloptions=drpcountry.options
print("Total length of all options",len(alloptions))

for opt in alloptions:
    print("Option:", opt.text, "| Value:", opt.get_attribute("value"))

# 1. select by visible text
drpcountry.select_by_visible_text("India")
print("Selected by text: ",drpcountry.first_selected_option.text)
sleep(1)

# 2. Select Argentina using its actual HTML value
drpcountry.select_by_value("ARG")
print("Selected by value: ",drpcountry.first_selected_option.text)
sleep(1)

# 3. Select by index
drpcountry.select_by_index(13)
print("Selected by index: ",drpcountry.first_selected_option.text)
sleep(1)

#select option from dropdown without using the built-in method
for opt in alloptions:
    if opt.text=="India":
        opt.click()
        print("Selected option is :",opt.text)
        break

# another way of storing all options
allOptions=driver.find_elements(By.XPATH,"//*[@rel-title='Select Country']//p//select//option")
print(len(allOptions))
driver.quit()
