# Step 1: Import required Selenium libraries
from time import sleep
from tkinter.tix import Select

import app
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


# Step 2: Open Chrome browser
driver = webdriver.Chrome()

# Step 3: Open OrangeHRM website
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

# Step 4: Wait up to 10 seconds for username field to appear
wait = WebDriverWait(driver, 10)

username = wait.until(
    EC.visibility_of_element_located((By.NAME, "username"))
)

# Step 5: Enter username
username.send_keys("Admin")

# Step 6: Enter password
driver.find_element(By.NAME, "password").send_keys("admin123")

# Step 7: Click Login button
driver.find_element(By.XPATH, "//button[@type='submit']").click()

# Step 8: Get actual page title
# actual_title = driver.title

# Step 9: Compare actual title with expected title
# expected_title = "OrangeHRM"
#
# if actual_title == expected_title:
#     print("Login Test Passed")
# else:
#     print("Login Test Failed")
sleep(5)
driver.find_element(By.XPATH,"//a[contains(@href, '/admin/viewAdminModule')]").click()
dropdown=Select(driver.find_elements(By.XPATH,"//i[contains(@class, 'bi-chevron-down')]"))
# print(dropdown.options)
dropdown.select_by_index(1)
# driver.find_element(By.LINK_TEXT,"/web/index.php/admin/viewAdminModule").click()
sleep(10)

# Step 10: Close browser
# driver.quit()