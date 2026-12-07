# Student Task Manager

**Course:** SE 513 – Software Testing  
**Track:** B – Testing a Newly-Developed System  
**Team Members:** Mohith Chinni and Venkata Teja Talasila

## Project Description

Student Task Manager is a simple Python application that helps students organize academic tasks. Users can add tasks with due dates, view tasks, mark tasks as completed, and delete tasks. The application also validates task names and prevents empty inputs.

## Technologies Used

Python, Streamlit, SQLite, pytest, pytest-cov, GitHub, and GitHub Actions.

## Installation

Install the required dependencies:

`python -m pip install -r requirements.txt`

## Run the Application

`python -m streamlit run app.py`

Open http://localhost:8501 in your browser.

## Run Automated Tests

`python -m pytest tests/ -v`

## Testing Techniques

- Unit testing
- Integration testing
- Boundary-value analysis
- Equivalence partitioning
- Negative testing
- System testing
- Acceptance testing
- Control-flow testing

## Generate Coverage Report

`python -m pytest tests/ -v --cov=task_manager --cov=database --cov=app --cov-branch --cov-report=term-missing --cov-report=html --cov-fail-under=85`

The HTML coverage report is available at `htmlcov/index.html`.

## Final Testing Results

| Metric | Result |
|---|---|
| Total tests | 22 |
| Passed tests | 22 |
| Failed tests | 0 |
| Statement coverage | 100% |
| Branch coverage | 100% |
| Coverage target | 85% |
| Total statements | 63 |
| Total branches | 14 |

The latest local test run achieved 100% statement and branch coverage across app.py, database.py, and task_manager.py, exceeding the original coverage target.

## Continuous Integration

GitHub Actions automatically runs tests on pushes and pull requests, enforces a minimum coverage threshold of 85%, and uploads the HTML coverage report.

An application file-path issue was identified during continuous integration testing. The issue was corrected using pathlib, and the subsequent GitHub Actions workflow completed successfully.

## Project Documentation

- [Control-Flow Testing](docs/control_flow.md)
- [Defect Log](docs/defect_log.md)

## Project Status

Application development, planned automated testing, coverage measurement, testing documentation, and continuous integration are complete.

All 22 automated tests passed locally with 100% statement and branch coverage. The latest GitHub Actions workflow also completed successfully.

Full code coverage does not guarantee that the application is free from defects.
