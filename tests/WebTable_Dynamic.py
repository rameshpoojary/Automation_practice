from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
chrome_options = Options()
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://opensource-demo.orangehrmlive.com/")
    driver.maximize_window()

    # Login
    wait.until(EC.visibility_of_element_located(
        (By.NAME, "username"))).send_keys("Admin")

    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Navigate to Admin
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Admin']"))).click()

    # Wait for table rows
    wait.until(EC.presence_of_all_elements_located(
        (By.XPATH, "//div[@class='oxd-table-body']//div[@class='oxd-table-card']")))

    rows = driver.find_elements(
        By.XPATH, "//div[@class='oxd-table-body']//div[@class='oxd-table-card']"
    )
    print("Total number of users:", len(rows))

    count = 0
    for row in rows:
        status = row.find_element(
            By.XPATH, ".//div[contains(@class,'oxd-table-cell')][5]"
        ).text
        if status == "Enabled":
            count += 1
    print("Number of enabled users:", count)
    print("Number of disabled users:", len(rows) - count)

finally:
    driver.quit()
