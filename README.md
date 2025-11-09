# Amazon Playwright Automation

This project automates a product search and cart operation flow on Amazon using Playwright (Python).

## Project Flow

* Open Amazon homepage
* Search for a product (value taken from test data)
* Apply filters (brand and price)
* Open first product in a new tab
* Reopen the same product in another new tab 
* Add product to cart


## Folder Structure

```
amazon/
│
├── data/                        # Test data files
│   └── test_data.json
│
├── pages/                       # Page Object Model (POM) classes
│   ├── home_page.py
│   ├── results_page.py
│   └── cart_page.py
│
├── tests/                       # Test Scripts
│   └── test_amazon_flow.py
│
├── utils/                       # Reusable Helpers (optional)
│   └── browser_utils.py
│
├── test_results/                # Test Execution Results (optional)
│
├── allure-results/              # Allure result storage (auto)
│
├── venv1/                       # Python virtual environment
│
├── conftest.py                  # Fixtures (for multi-browser setup)
├── pytest.ini                   # Pytest configurations
├── README.md                    # Project documentation
├── requirements.txt             # Python dependencies
└── report.html                  # Generated HTML test report



This command is used to activate your Python virtual environment.

```
source venv1/bin/activate

## Run Test 

```
pytest -v

```

## Requirements

* Python 3+
* Playwright
* Pytest

## Install Dependencies

```
pip install -r requirements.txt
playwright install

```

## Test Data

The product name is taken from `data/test_data.json`.

## Reports

configured automatic HTML reporting using pytest-html or use Playwright trace viewer.


