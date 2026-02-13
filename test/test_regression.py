import pytest
import logging
from conftest import URL

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO)

@pytest.mark.regression
def test_valid_login(driver):
    logging.info("REG-01: Open login page")
    driver.get(f"{URL}/login")
    wait = WebDriverWait(driver, 20)  
    logging.info("Enter credentials")
    email_input = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[data-qa='login-email']")
    ))
    email_input.send_keys("nurbibirahmanberdy@gmail.com")

    password_input = driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-password']")
    password_input.send_keys("Password123")

    login_btn = driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']")
    driver.execute_script("arguments[0].scrollIntoView(true);", login_btn)
    driver.execute_script("arguments[0].click();", login_btn)

    logging.info("Verify successful login")
    account_info = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//*[contains(text(), 'Logged in as')]")
    ))
    assert account_info.is_displayed()
    logging.info("PASS: Login successful")


@pytest.mark.regression
def test_search_product(driver):
    logging.info("REG-02: Open homepage")
    driver.get(URL)

    logging.info("Open Products page")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Products')]"))
    ).click()

    logging.info("Search for product: Dress")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "search"))
    ).send_keys("Dress")

    driver.find_element(By.ID, "submit_search").click()

    logging.info("Verify search results")
    assert "Dress" in driver.page_source
    logging.info("PASS: Search working")


@pytest.mark.regression
def test_add_to_cart(driver):
    logging.info("REG-03: Open Products page")
    driver.get(f"{URL}/products")
    wait = WebDriverWait(driver, 15)

    logging.info("Add first product to cart using JS click to bypass ads")
    add_to_cart_btn = wait.until(EC.presence_of_element_located((By.XPATH, "(//a[contains(text(),'Add to cart')])[1]")))

    driver.execute_script("arguments[0].scrollIntoView(true);", add_to_cart_btn)
    driver.execute_script("arguments[0].click();", add_to_cart_btn)

    logging.info("Verify product added popup")
    popup = wait.until(EC.visibility_of_element_located((By.ID, "cartModal")))
    assert popup.is_displayed()
    logging.info("PASS: Product added to cart")

@pytest.mark.regression
def test_view_cart(driver):
    logging.info("REG-04: Open homepage")
    driver.get(URL)

    logging.info("Open Cart page")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Cart')]"))
    ).click()

    logging.info("Verify cart page loaded")
    assert "Shopping Cart" in driver.page_source
    logging.info("PASS: Cart opened successfully")


@pytest.mark.regression
def test_logout(driver):
    logging.info("REG-05: Direct Login and Logout")
    driver.get(f"{URL}/login")
    wait = WebDriverWait(driver, 20)

    # Кіру
    email_input = wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[data-qa='login-email']")
    ))
    email_input.send_keys("nurbibirahmanberdy@gmail.com")
    driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-password']").send_keys("Password123")

    login_btn = driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']")
    driver.execute_script("arguments[0].scrollIntoView(true);", login_btn)
    driver.execute_script("arguments[0].click();", login_btn)

    logging.info("Click Logout")
    logout_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//a[contains(@href, '/logout')]")
    ))
    driver.execute_script("arguments[0].scrollIntoView(true);", logout_btn)
    driver.execute_script("arguments[0].click();", logout_btn)

    logging.info("Verify login page title")
    login_title = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//h2[contains(text(), 'Login')]")
    ))
    assert login_title.is_displayed()
    logging.info("PASS: Logout successful")

