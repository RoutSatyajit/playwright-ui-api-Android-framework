# Automation Framework

## Overview

This Automation Framework is a scalable, enterprise-grade test automation solution designed to support:

* Web UI Automation using Playwright
* API Automation using Requests/HTTPX
* Mobile Automation using Appium
* Database Validation
* Cross-Environment Execution (DEV, QA, UAT, PROD)
* Jenkins CI/CD Integration
* GitHub Actions Integration
* Docker Execution
* Allure Reporting
* AI-Powered Self-Healing and Failure Analysis
* Data-Driven Testing
* Parallel Execution

The framework follows industry-standard design patterns such as:

* Page Object Model (POM)
* API Client Pattern
* Fixture-Based Architecture
* Environment-Based Configuration
* Reusable Utility Layer

---

# Project Structure

```text
AutomationFramework/
│
├── config/
├── tests/
├── pages/
├── api/
├── locators/
├── data/
├── utils/
├── db/
├── ai/
├── reports/
├── mobile/
├── fixtures/
├── resources/
├── .github/
├── jenkins/
├── docker/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

---

# Framework Components

## config/

Contains all environment-specific configurations.

### Files

| File        | Purpose                         |
| ----------- | ------------------------------- |
| dev.env     | Development environment         |
| qa.env      | QA environment                  |
| uat.env     | UAT environment                 |
| prod.env    | Production environment          |
| settings.py | Loads environment variables     |
| config.py   | Common framework configurations |

### Example

```env
BASE_URL=https://qa.example.com
BASE_API_URL=https://api.qa.example.com
USERNAME=testuser
PASSWORD=password123
```

---

## tests/

Contains all automated test cases.

### UI Tests

```text
tests/ui/
```

Examples:

```text
test_login.py
test_dashboard.py
test_payment.py
```

### API Tests

```text
tests/api/
```

Examples:

```text
test_auth_api.py
test_user_api.py
test_payment_api.py
```

### Mobile Tests

```text
tests/mobile/android/
```

Examples:

```text
test_login_android.py
test_payment_android.py
```

### Integration Tests

```text
tests/integration/
```

Examples:

```text
test_ui_api.py
test_end_to_end.py
```

---

## pages/

Contains Page Object Model implementation.

### Web Pages

```text
pages/web/
```

Examples:

```text
login_page.py
dashboard_page.py
payment_page.py
```

### Mobile Pages

```text
pages/mobile/
```

Examples:

```text
android_login_page.py
android_payment_page.py
```

---

## api/

Contains API automation components.

### clients/

Reusable API clients.

Examples:

```text
auth_client.py
user_client.py
payment_client.py
```

### payloads/

Request payload templates.

Examples:

```text
login_payload.py
payment_payload.py
```

### schemas/

Response schema validations.

Examples:

```text
login_schema.py
payment_schema.py
```

---

## locators/

Stores all UI locators.

Examples:

```text
login_locators.py
dashboard_locators.py
```

Sample:

```python
USERNAME = "#username"
PASSWORD = "#password"
LOGIN_BUTTON = "#login"
```

---

## data/

Contains test data files.

Examples:

```text
testdata.json
users.xlsx
environment_data.yaml
```

Used for:

* Data-driven testing
* Environment-specific test data
* Bulk user execution

---

## utils/

Reusable framework utilities.

### Available Utilities

| File                | Purpose              |
| ------------------- | -------------------- |
| logger.py           | Logging              |
| api_helper.py       | API helpers          |
| db_helper.py        | Database helpers     |
| excel_reader.py     | Excel operations     |
| json_helper.py      | JSON operations      |
| random_generator.py | Random test data     |
| screenshot.py       | Screenshot utilities |
| retry_helper.py     | Retry mechanism      |

---

## db/

Database connectivity layer.

Supports:

* MySQL
* Oracle
* PostgreSQL

Examples:

```text
mysql_client.py
oracle_client.py
postgres_client.py
```

---

## ai/

AI-powered framework enhancements.

### Features

#### Locator Healing

Automatically detects changed locators.

#### Test Generation

Generates test cases from requirements.

#### Failure Analysis

Analyzes:

* Screenshots
* Logs
* Playwright traces
* API responses

#### Ollama Integration

Supports local AI execution.

Files:

```text
ollama_client.py
locator_healing.py
test_generator.py
failure_analyzer.py
```

---

## reports/

Stores execution reports.

### Structure

```text
reports/
├── allure-results/
├── screenshots/
└── logs/
```

---

## mobile/

Mobile automation setup.

### Files

```text
appium_driver.py
capabilities.py
```

### APK Storage

```text
mobile/apk/
```

---

## fixtures/

Reusable Pytest fixtures.

### browser_fixture.py

Provides:

* Browser launch setup
* Browser context configuration
* Application launch

### api_fixture.py

Provides:

* API client setup
* Authentication token management

### mobile_fixture.py

Provides:

* Appium driver setup
* Device initialization

### db_fixture.py

Provides:

* Database connection management

---

## resources/

Stores reusable resources.

Examples:

```text
test_users.json
test_cards.json
constants.py
```

---

## Jenkins Integration

Jenkins pipeline located at:

```text
jenkins/Jenkinsfile
```

Example execution:

```bash
pytest tests/
```

Allure report generation:

```bash
allure generate reports/allure-results --clean
```

---

## GitHub Actions

Workflow:

```text
.github/workflows/automation.yml
```

Triggers:

* Push
* Pull Request
* Scheduled Runs

---

## Docker Support

### Build Image

```bash
docker build -t automation-framework .
```

### Run Tests

```bash
docker run automation-framework
```

### Docker Compose

```bash
docker-compose up
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd AutomationFramework
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/Mac

```bash
python -m venv .venv
source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Playwright Browsers

```bash
playwright install
```

---

# Execution

## UI Tests

```bash
pytest tests/ui
```

## API Tests

```bash
pytest tests/api
```

## Mobile Tests

```bash
pytest tests/mobile
```

## Integration Tests

```bash
pytest tests/integration
```

---

# Parallel Execution

Install:

```bash
pip install pytest-xdist
```

Run:

```bash
pytest -n auto
```

---

# Environment Execution

QA

```bash
set ENV=qa
pytest
```

UAT

```bash
set ENV=uat
pytest
```

Linux/Mac

```bash
export ENV=uat
pytest
```

---

# Allure Reporting

Run Tests

```bash
pytest --alluredir=reports/allure-results
```

Generate Report

```bash
allure generate reports/allure-results --clean
```

Open Report

```bash
allure open
```

---

# Best Practices

* Use Page Object Model for UI automation.
* Keep locators separate from page actions.
* Store environment-specific data in .env files.
* Use API clients for all API interactions.
* Avoid hardcoded test data.
* Use reusable fixtures.
* Keep tests independent.
* Use Allure annotations for reporting.
* Enable Playwright traces for failure debugging.

---

# Future Enhancements

* iOS Automation
* AI-based Test Case Generation
* AI Self-Healing Locators
* Visual Testing
* Accessibility Testing
* Performance Testing Integration
* Kubernetes Execution
* Cloud Device Farm Integration

---

# Author

Satyajit Rout

Version: 1.0.0
