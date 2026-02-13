import logging
import pytest
from conftest import URL
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.smoke
def test_homepage_loads(driver):
    logging.info("SMOKE: Opening homepage")
    driver.get(URL)

    WebDriverWait(driver, 10).until(
        EC.title_contains("Automation")
    )

    logging.info("SMOKE: Homepage loaded successfully")
    assert "Automation" in driver.title


@pytest.mark.smoke
def test_products_page_opens(driver):
    logging.info("SMOKE: Opening products page")
    driver.get(URL)

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Products')]"))
    ).click()

    logging.info("SMOKE: Products page opened")
    assert "All Products" in driver.page_source


@pytest.mark.smoke
def test_login_page_opens(driver):
    logging.info("SMOKE: Opening login page")
    driver.get(URL)

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Signup / Login')]"))
    ).click()

    logging.info("SMOKE: Login page opened")
    assert "Login to your account" in driver.page_source


@pytest.mark.smoke
def test_contact_page_opens(driver):
    logging.info("SMOKE: Opening contact page")
    driver.get(URL)

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Contact us')]"))
    ).click()

    logging.info("SMOKE: Contact page opened")
    assert "Get In Touch" in driver.page_source


@pytest.mark.smoke
def test_cart_page_opens(driver):
    logging.info("SMOKE: Opening cart page")
    driver.get(URL)

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Cart')]"))
    ).click()

    logging.info("SMOKE: Cart page opened")
    assert "Shopping Cart" in driver.page_source
