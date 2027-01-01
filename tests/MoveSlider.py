from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/slider")

    slider = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[@type='range']")
    ))

    actions = ActionChains(driver)
    sleep(3)
    # Move slider to the right
    actions.click_and_hold(slider).move_by_offset(50, 0).release().perform()
    # Get selected value
    value = slider.get_attribute("value")
    print("Slider value:", value)
    sleep(3)

finally:
    driver.quit()