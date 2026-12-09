# Selenium Automation Testing with CI/CD Pipeline

## 1. Project Overview

This project implements automated testing of the **SauceDemo** e-commerce website using Selenium WebDriver and Python's pytest framework.

It includes 15 automated test cases covering login, shopping cart, checkout, and inventory functionalities.

A Continuous Integration and Continuous Deployment (CI/CD) pipeline is implemented using GitHub Actions. The pipeline automatically executes Selenium tests and generates an HTML test report. After successful testing on the main branch, the report is deployed to GitHub Pages.

## 2. Project Objectives

- Automate functional testing using Selenium WebDriver.
- Execute test cases using pytest.
- Validate positive and negative application scenarios.
- Generate detailed HTML test reports.
- Automate testing through GitHub Actions.
- Deploy test reports using GitHub Pages.
- Prevent deployment when automated tests fail.

## 3. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Selenium WebDriver | Browser automation |
| pytest | Test execution framework |
| pytest-html | HTML test report generation |
| Google Chrome | Browser under test |
| Git & GitHub | Version control |
| GitHub Actions | CI/CD automation |
| GitHub Pages | Report deployment |
| VS Code | Development environment |

## 4. Project Structure

```text
CI_CD_Automation_Assignment_04/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── tests/
│   ├── test_login.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   └── test_inventory.py
│
├── reports/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.12 or later
- Google Chrome
- Git
- Visual Studio Code

### Step 1: Clone the repository

```bash
git clone https://github.com/manallodhi/CI_CD_Automation_Assignment_04.git
```

### Step 2: Open the project directory

```bash
cd CI_CD_Automation_Assignment_04
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Running Automated Tests

To execute all test cases:

```bash
pytest -v
```

To execute a specific test file:

```bash
pytest tests/test_login.py -v
```

To generate an HTML test report:

```bash
mkdir reports
pytest -v --html=reports/final_report.html --self-contained-html
```

The generated report will be available at:

```text
reports/final_report.html
```

## 7. Automated Test Cases

A total of 15 test cases are implemented.

### Login Module

| Test ID | Test Scenario |
|---|---|
| TC01 | Login with valid credentials |
| TC02 | Login with invalid password |
| TC07 | Login with locked-out user |
| TC08 | Logout successfully |

### Shopping Cart Module

| Test ID | Test Scenario |
|---|---|
| TC03 | Add product to cart |
| TC04 | Remove product from cart |
| TC12 | Add two products to cart |
| TC13 | Continue shopping |

### Checkout Module

| Test ID | Test Scenario |
|---|---|
| TC05 | Checkout with a missing required field |
| TC06 | Complete checkout successfully |
| TC14 | Verify subtotal, tax and total |
| TC15 | Cancel checkout and return to cart |

### Inventory Module

| Test ID | Test Scenario |
|---|---|
| TC09 | Verify product details |
| TC10 | Sort products by price (low to high) |
| TC11 | Sort products by name (Z to A) |

## 8. CI/CD Pipeline

The project uses GitHub Actions to automate the testing and deployment process.

### Continuous Integration (CI)

The CI pipeline is triggered when:

- Code is pushed to the main branch.
- A Pull Request is created targeting the main branch.

The pipeline performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs Google Chrome.
4. Installs project dependencies.
5. Executes all Selenium test cases.
6. Generates an HTML test report.
7. Uploads the report as a GitHub Actions artifact.

### Continuous Deployment (CD)

The deployment job runs only when:

- The event is a push to the main branch.
- The testing job completes successfully.

The generated HTML report is uploaded to GitHub Pages.

If automated tests fail, the deployment job is skipped.

## 9. CI/CD Workflow Verification

The pipeline was verified through the following scenarios:

**Scenario 1: Successful execution**

- All 15 Selenium test cases passed.
- The HTML report was generated.
- GitHub Pages deployment completed successfully.

**Scenario 2: Intentional test failure**

- An incorrect assertion was temporarily introduced into TC01.
- GitHub Actions detected the failure.
- The testing job failed.
- The deployment job was skipped.

**Scenario 3: Corrected test execution**

- The original TC01 assertion was restored.
- A checkout validation synchronization issue in TC05 was corrected.
- All 15 test cases passed.
- The Pull Request checks passed.
- Deployment remained skipped until the Pull Request was merged.

**Final result:** All 15 test cases passed after the corrections, and the deployment completed successfully following the merge into the main branch.

## 10. Test Report

The latest automated HTML test report is available through GitHub Pages:

[View Selenium Test Report](https://manallodhi.github.io/CI_CD_Automation_Assignment_04/final_report.html)

## 11. GitHub Repository

[CI/CD Automation Assignment 04 – GitHub Repository](https://github.com/manallodhi/CI_CD_Automation_Assignment_04)

## 12. Conclusion

This project demonstrates how Selenium WebDriver, pytest, GitHub Actions, and GitHub Pages can be integrated to automate software testing and report deployment.

The implemented pipeline ensures that test execution is performed automatically and deployment occurs only after successful test completion.