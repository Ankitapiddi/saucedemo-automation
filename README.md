# SauceDemo E-Commerce QA Automation Framework

An end-to-end UI test automation framework built in **Python** using **Selenium WebDriver** and **Pytest**, structured around the **Page Object Model (POM)** design pattern.

## Tech Stack
* **Language:** Python 3.13
* **Browser Automation:** Selenium WebDriver (Explicit Waits & Chrome Guest Mode)
* **Test Runner & Fixtures:** Pytest (`pytest.ini`, `conftest.py` hooks)
* **Reporting & Debugging:** `pytest-html` self-contained reports & automatic failure screenshots

## Project Structure
```text
saucedemo-automation/
├── pages/                  # Page Object classes & locators
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
├── tests/                  # Automated test suites
│   ├── test_login.py
│   ├── test_cart.py
│   └── test_checkout.py
├── reports/                # Generated HTML execution reports
├── screenshots/            # Auto-captured PNGs on test failure
├── conftest.py             # WebDriver fixture & failure screenshot hook
├── pytest.ini              # Default Pytest CLI & reporting configuration
└── requirements.txt        # Project dependencies