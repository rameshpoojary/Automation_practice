from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Frames.html")
driver.maximize_window()
# sleep(10)
wait= WebDriverWait(driver, 10)
element=wait.until(EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='Iframe with in an Iframe']")))
element.click()
# driver.find_element(By.XPATH, "//a[normalize-space()='Iframe with in an Iframe']").click()

# switch to outer frame
outeriframe= driver.find_element(By.XPATH, "//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(outeriframe)

# switch to inner frame
inneriframe= driver.find_element(By.XPATH, "/html/body/section/div/div/iframe")
driver.switch_to.frame(inneriframe)

element1=wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='text']")))
element1.send_keys("Iframe with in an Iframe")

# directly switch to parent frame
driver.switch_to.parent_frame()
element2=driver.find_element(By.XPATH, "//input[@type='submit']")
