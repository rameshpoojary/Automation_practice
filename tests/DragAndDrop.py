from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/droppable")

    # Locate source and target elements
    source = wait.until(EC.visibility_of_element_located((By.ID, "draggable")))
    target = driver.find_element(By.ID, "droppable")

    # Perform drag and drop
    actions = ActionChains(driver)
    actions.drag_and_drop(source, target).perform()

    # Verify result
    print(target.text)

finally:
    driver.quit()