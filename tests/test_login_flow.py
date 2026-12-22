from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_login(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/")

    login = LoginPage(driver)

    login.enter_username("Admin")
    login.enter_password("admin123")
    login.click_login()

    wait = WebDriverWait(driver, 20)
    wait.until(EC.url_contains("/dashboard/index"))
    wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//*[normalize-space()='Dashboard']")
    ))

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[normalize-space()='Admin']")
    )).click()
    wait.until(EC.url_contains("/admin/viewSystemUsers"))
    wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//*[normalize-space()='System Users']")
    ))

    wait.until(EC.element_to_be_clickable(
        (By.CSS_SELECTOR, ".oxd-userdropdown-tab")
    )).click()
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//a[normalize-space()='Logout']")
    )).click()

    wait.until(EC.visibility_of_element_located((By.NAME, "username")))
    assert driver.current_url.endswith("/auth/login")