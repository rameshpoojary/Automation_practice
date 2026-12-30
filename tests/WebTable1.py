from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/tables")
    driver.maximize_window()

    # Locate table
    table = driver.find_element(By.ID, "table1")

    # Count rows
    rows = table.find_elements(By.XPATH, ".//tbody/tr")
    print("Total rows:", len(rows))

    # Count columns
    columns = table.find_elements(By.XPATH, ".//thead/tr/th")
    print("Total columns:", len(columns))

    # Print all table data
    for row in rows:
        cells = row.find_elements(By.TAG_NAME, "td")

        for cell in cells:
            print(cell.text, end=" | ")

        print()

finally:
    driver.quit()
