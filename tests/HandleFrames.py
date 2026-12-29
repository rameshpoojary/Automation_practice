from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://ui.vision/demo/webtest/frames/")
driver.maximize_window()

# 1. Switch into Frame 1, type text, and return to main page
frame1= driver.find_element(By.XPATH, "//frame[@src='frame_1.html']")
driver.switch_to.frame(frame1)
driver.find_element(By.XPATH, "//input[@name='mytext1']").send_keys("Frame 1 Input")
driver.switch_to.default_content()  # go back to main pages
sleep(3)

# 2. Switch into Frame 2, type text, and return to main page
frame2= driver.find_element(By.XPATH, "//frame[@src='frame_2.html']")
driver.switch_to.frame(frame2)
driver.find_element(By.XPATH, "//input[@name='mytext2']").send_keys("Frame 2 Input")
driver.switch_to.default_content()  # go back to main page
sleep(2)

# 3. Switch into Frame 3, type text, and return to main page
frame3= driver.find_element(By.XPATH, "//frame[@src='frame_3.html']")
driver.switch_to.frame(frame3)
driver.find_element(By.XPATH, "//input[@name='mytext3']").send_keys("Frame 3 Input")
driver.switch_to.default_content()  # go back to main page
sleep(4)
driver.close()




