import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

URL = "https://automationexercise.com"

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--start-maximized")
    options.add_argument("--headless=new") 
    
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()