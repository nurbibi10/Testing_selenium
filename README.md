# ASIKK8 Automation Test Project

![Automation](https://img.shields.io/badge/Automation-Selenium-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pytest](https://img.shields.io/badge/TestFramework-Pytest-orange)

---

## Project Overview

This project contains automated test scripts for [Automation Exercise](https://automationexercise.com), a demo e-commerce website.  
The automation is implemented using **Python**, **Selenium**, and **Pytest**.  

The main goal of this project is to validate the website’s critical functionalities, including login, search, product management, cart operations, and logout, while covering both **positive** and **negative** test scenarios.

---

## Website Details

- **URL:** [https://automationexercise.com](https://automationexercise.com)  
- **Description:** A demo e-commerce platform used for learning automation testing. Key features:  
  - User registration and login  
  - Product search and filtering  
  - Adding products to cart  
  - Checkout process  
  - Logout  

---

## Project Structure

asikk8/
├── tests/
│ ├── test_regression.py # Regression tests (positive scenarios)
│ ├── test_negative.py # Negative tests (invalid inputs, empty fields)
│ ├── test_smoke.py # Smoke tests 
├── conftest.py # WebDriver fixture & base URL
├── pytest.ini # Pytest configuration
├── README.md # Project documentation
└── report.html # Generated HTML test report

---

## Test Strategy

### Approach
- **Black-box testing**: Functional and regression testing without accessing internal code.  
- **Risk-based reasoning**: Focus on features that are critical for business operations.

### Risk-based Reasoning
| Feature | Risk Level | Reason |
|---------|-----------|--------|
| Login/Logout | High | Authentication is critical for security and user sessions |
| Search/Add to Cart | Medium | Transactional functionality affects user experience and revenue |
| Empty/Invalid Inputs | Low-Medium | Ensures system handles errors gracefully |

### Types of Testing
- **Smoke Testing**: Quick check of main pages (Homepage, Login, Products, Cart).  
- **Regression Testing**: Verify all functional flows for logged-in users.  
- **Negative Testing**: Invalid credentials, empty forms, and empty search submissions.

---

## Test Coverage

**Positive Scenarios:**
- Valid Login  
- Product Search  
- Add Product to Cart  
- View Cart  
- Logout  

**Negative Scenarios:**
- Invalid Login  
- Empty Login Form  
- Empty Product Search  

---

## Automation Approach

- **Framework:** Python + Selenium + Pytest  
- **Techniques for stability:**  
  - Explicit waits (`WebDriverWait`) for dynamic elements  
  - JS click and `scrollIntoView` to ensure elements are interactable  
  - Headless Chrome support for CI/CD pipelines  
- **Test organization:** Positive and negative tests separated in different files (`test_regression.py` and `test_negative.py`)

---

## How to Run Tests

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/asikk8-tests.git
cd asikk8-tests
```
2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Run all tests and generate an HTML report:**
```bash
pytest --html=report.html --self-contained-html
```

4. **View test report:**
Open ```report.html``` in a browser to see the full test results, including pass/fail status and execution details.

## Logs & Reports

**Execution Logs:** All test steps and messages are logged in the terminal.

**HTML Report:** Generated using pytest-html. Shows test list, pass/fail status, and execution details.

## Tools & Technologies

Python 3.11

Selenium WebDriver

Pytest

Pytest-html for HTML reports

Chrome / ChromeDriver