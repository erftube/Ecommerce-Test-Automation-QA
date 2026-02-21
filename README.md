# Ecommerce Test Automation QA

This repository contains an automated test suite for the **nopCommerce admin portal**. The framework uses **Python**, **Selenium WebDriver**, and **pytest**, supporting data-driven testing and HTML reports.

---

## Project Structure

```
.
├── Configurations/         # Configuration files (e.g., config.ini)
├── Reports/                # HTML reports generated after test runs
├── Screenshots/            # Screenshots captured during test failures or validations
├── TestData/               # Test data files (Excel, CSV)
├── pageObjects/            # Page Object Model classes for different pages
├── testCases/              # Test case scripts
├── utilities/              # Utility modules (logger, Excel reader, random data generator, etc.)
├── run_tests.sh            # Bash script to run tests
├── requirements.txt        # Python dependencies
├── pytest.ini              # Pytest configuration
└── README.md               # Project documentation
```

---

## Features

- Cross-browser support: Chrome, Firefox, Edge, Safari
- Page Object Model for reusable and maintainable page interactions
- Data-driven testing using Excel and CSV
- Random test data generation for creating new customers
- Pytest markers for SANITY and REGRESSION suites
- HTML reports for detailed test results
- Screenshots automatically captured on failures

---

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd nopCommerce-Automation-Project-master
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux/macOS
   .\.venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   ```

3. Configure `config.ini` in `Configurations/` with base URL, admin email, and password.

4. Run tests using the bash script:
   ```bash
   bash run_tests.sh <browser>
   # Example: bash run_tests.sh chrome
   ```

---

## Running Tests Directly with Pytest

Run an individual test file or test case:
```bash
pytest -v testCases/test_login.py --browser chrome
```

### Pytest Markers
- `@pytest.mark.sanity` : Runs the SANITY test suite
- `@pytest.mark.regression` : Runs the REGRESSION test suite

---

## Reports and Screenshots
- HTML reports are generated in the `Reports/` folder.
- Screenshots of failures are saved in `Screenshots/`.

---

## Notes
- Ensure the virtual environment is activated before running tests.
- Verify that the ChromeDriver, GeckoDriver, or EdgeDriver is installed and in your PATH.
- Update test data in `TestData/` as needed for data-driven tests.

