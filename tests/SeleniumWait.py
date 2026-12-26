
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

# Launch Chrome browser
driver = webdriver.Chrome()

# Explicit wait declarationse
mywait = WebDriverWait(
    driver,
    10,
    poll_frequency=2,
    ignored_exceptions=[NoSuchElementException]
)

try:
    # Open Google
    driver.get("https://www.google.com/")

    # Maximize browser
    driver.maximize_window()

    # Locate search box
    searchbox = mywait.until(
        EC.visibility_of_element_located((By.NAME, "q"))
    )

    # Enter search text
    searchbox.send_keys("Selenium")

    # Submit search
    searchbox.submit()

    # Wait until Selenium search result is clickable
    searchlink = mywait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h3[text()='Selenium']")
        )
    )
    # Click search result
    searchlink.click()
finally:
    driver.quit()
