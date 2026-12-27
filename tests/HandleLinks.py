
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/")
    driver.maximize_window()

    wait = WebDriverWait(driver, 10)

    # Wait until links are available
    wait.until(
        EC.presence_of_element_located((By.XPATH, "//a"))
    )

    # Find all links
    links = driver.find_elements(By.XPATH, "//a")

    # Count total links
    print("Total number of links:", len(links))

    # Print link names and URLs
    for link in links:
        print("Link Name:", link.text.strip())
        print("Link URL:", link.get_attribute("href"))
        print("-------------------------")

finally:
    driver.quit()
