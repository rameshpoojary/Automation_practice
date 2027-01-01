from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://demoqa.com/buttons")

actions = ActionChains(driver)

# Double click
double_click = driver.find_element(By.ID, "doubleClickBtn")
actions.double_click(double_click).perform()

# Right click
right_click = driver.find_element(By.ID, "rightClickBtn")
actions.context_click(right_click).perform()

# Normal click
click = driver.find_element(
    By.XPATH, "//button[text()='Click Me']"
)
actions.click(click).perform()

driver.quit()