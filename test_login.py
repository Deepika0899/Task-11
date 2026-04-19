import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.guvi.in/"
LOGIN_URL = "https://www.guvi.in/sign-in/"

# ------------------------------
# Test 1: Validate Login Button URL
# ------------------------------
def test_validate_login_url(setup):
    driver = setup
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 15)

    # Updated locator for Login button
    login_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'sign-in')]"))
    )
    login_btn.click()

    wait.until(EC.url_contains("sign-in"))

    assert "sign-in" in driver.current_url


# ------------------------------
# Test 2: Validate Input Fields
# ------------------------------
def test_validate_input_fields(setup):
    driver = setup
    driver.get(LOGIN_URL)

    wait = WebDriverWait(driver, 15)

    username = wait.until(EC.visibility_of_element_located((By.ID, "email")))
    password = wait.until(EC.visibility_of_element_located((By.ID, "password")))

    assert username.is_enabled()
    assert password.is_enabled()


# ------------------------------
# Test 3: Positive Login
# ------------------------------
def test_positive_login(setup):
    driver = setup
    driver.get(LOGIN_URL)

    wait = WebDriverWait(driver, 15)

    driver.find_element(By.ID, "email").send_keys("deepi.ramalinagam@gmail.com")
    driver.find_element(By.ID, "password").send_keys("Deepika@123")

    login_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]"))
    )
    login_btn.click()

    # Wait for successful login (URL change or dashboard)
    wait.until(EC.url_changes(LOGIN_URL))

    assert driver.current_url != LOGIN_URL


# ------------------------------
# Test 4: Negative Login
# ------------------------------
def test_negative_login_invalid(setup):
    driver = setup
    driver.get(LOGIN_URL)

    wait = WebDriverWait(driver, 15)

    driver.find_element(By.ID, "email").send_keys("Incorrect@email.com")
    driver.find_element(By.ID, "password").send_keys("wrongpassword")

    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()

    # Updated error locator (generic)
    error = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'Invalid')]"))
    )

    assert error.is_displayed()


# ------------------------------
# Test 5: Submit Button Validation
# ------------------------------
def test_submit_button_click(setup):
    driver = setup
    driver.get(LOGIN_URL)

    wait = WebDriverWait(driver, 15)

    login_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Login')]"))
    )

    login_btn.click()

    # Expect validation message
    validation = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'required')]"))
    )

    assert validation.is_displayed()