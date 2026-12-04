# Inventory Management System – CI Automation Using Jenkins

## 1. Project Overview

The Inventory Management System is a Python Flask-based application used to manage product details and stock quantities.

Jenkins is integrated to automate the Continuous Integration (CI) process, including source code checkout, dependency installation, automated testing, and report generation.

## 2. Objectives

- Develop an inventory management application using Python.
- Perform product and stock management operations.
- Store product information using JSON.
- Integrate GitHub with Jenkins.
- Automate testing using Pytest.
- Execute Freestyle, Pipeline, and Matrix jobs.

## 3. Technologies Used

- Python
- Flask
- JSON
- Pytest
- Git and GitHub
- Jenkins

## 4. Project Structure

```text
Inventory-Management-System/
│
├── app.py
├── inventory.py
├── requirements.txt
├── pytest.ini
├── Jenkinsfile
├── README.md
│
├── tests/
│   ├── __init__.py
│   └── test_inventory.py
│
└── reports/
```

## 5. Application Features

- Add new products.
- View all products.
- Update product quantity.
- Delete products.
- Check stock availability.
- Generate low-stock alerts.
- Validate product price and quantity.

## 6. Installation and Execution

Clone the repository:

```bash
git clone https://github.com/JahnaviReddy28/Inventory-Management-System.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Application URL: `http://127.0.0.1:5000`

## 7. Automated Testing

Run automated tests using:

```bash
python -m pytest -v
```

### Expected Output

```text
10 passed
```

All 10 test cases should pass successfully.

## 8. Jenkins CI Automation

Three Jenkins jobs are configured:

| Jenkins Job | Purpose |
|---|---|
| Inventory-CI-Freestyle | Automates build and testing through GUI configuration |
| Inventory-CI-Pipeline | Automates CI using Jenkinsfile |
| Inventory-CI-Matrix | Tests using Python 3.11 and Python 3.12 |

## 9. Expected Jenkins Output

```text
Source Code Checkout       SUCCESS
Dependency Installation    SUCCESS
Automated Testing          SUCCESS
Application Validation     SUCCESS
Report Generation          SUCCESS
Build Verification        SUCCESS

Final Build Status: SUCCESS
```

## 10. Test Reports

- **JUnit XML Report:** Stores automated test results for Jenkins.
- **HTML Report:** Displays test results in a browser.
- **Artifact Archiving:** Stores important project files and reports in Jenkins.

## 11. Conclusion

This project demonstrates how to develop an inventory management application using Python Flask and automate its testing using Jenkins.

It provides practical knowledge of Git, GitHub, Pytest, Jenkins Freestyle, Pipeline, Matrix projects, and Continuous Integration.

## 12. GitHub Repository

[Inventory Management System – GitHub](https://github.com/JahnaviReddy28/Inventory-Management-System)
