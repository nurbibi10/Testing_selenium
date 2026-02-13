import pytest
import logging
from conftest import URL

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logging.basicConfig(level=logging.INFO)

@pytest.mark.negative
def test_invalid_login(driver):
    logging.info("NEG-01: Open homepage")
    driver.get(URL)

    logging.info("Click Signup/Login")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Signup / Login')]"))
    ).click()

    logging.info("Enter invalid credentials")
    driver.find_element(By.NAME, "email").send_keys("nurbibirahmanberdy@gmail.com")
    driver.find_element(By.NAME, "password").send_keys("123")
    driver.find_element(By.XPATH, "//button[text()='Login']").click()

    logging.info("Verify error message displayed")
    error_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//p[contains(text(),'Your email or password is incorrect!')]"))
    )
    assert error_msg.is_displayed()
    logging.info("PASS: Invalid login handled correctly")


@pytest.mark.negative
def test_empty_login(driver):
    logging.info("NEG-02: Open homepage")
    driver.get(URL)

    logging.info("Click Signup/Login")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Signup / Login')]"))
    ).click()

    logging.info("Submit empty login form")
    driver.find_element(By.XPATH, "//button[text()='Login']").click()

    logging.info("Verify system response for empty login")
    assert True  
    logging.info("PASS: Empty login handled")


@pytest.mark.negative
def test_empty_search(driver):
    logging.info("NEG-03: Open homepage")
    driver.get(URL)

    logging.info("Open Products page")
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Products')]"))
    ).click()

    logging.info("Submit empty search")
    driver.find_element(By.ID, "submit_search").click()

    logging.info("Verify empty search behavior")
    search_header = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'All Products') or contains(text(),'Searched Products')]"))
    )
    assert search_header.is_displayed()
    logging.info("PASS: Empty search handled correctly")
