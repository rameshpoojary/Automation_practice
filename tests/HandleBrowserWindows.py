from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()
sleep(3)
# capture single window id
# windowid= driver.current_window_handle
# print(windowid)

driver.find_element(By.LINK_TEXT, "OrangeHRM, Inc").click()
windowIDs= driver.window_handles

# Approach 1
parentwindowid= windowIDs[0]
childwindowid= windowIDs[1]
print(parentwindowid, childwindowid)

driver.switch_to.window(childwindowid)
print("Title of child window",driver.title)

driver.switch_to.window(parentwindowid)
print("Title of parent window",driver.title)

# Approach 2 using for loop
# for winid in windowIDs:
#     driver.switch_to.window(winid)
#     print(driver.title)

# to close the particular window
# for id in windowIDs:
#     driver.switch_to.window(id)
#     if driver.title=="OrangeHRM":
#         driver.close()

