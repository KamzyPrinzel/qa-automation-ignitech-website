# OpenCart Automation Framework

This project demonstrates automated end-to-end testing of a production-ready website using **Selenium WebDriver**, **PyTest**, and **Allure Reporting**.

The framework follows **Page Object Model (POM)** design principles and captures **screenshots for both passed and failed tests**, with detailed step-wise reporting.

# Test Scenarios Covered
- Homepage visibility validation
- Navigation menu validation:
  - About
  - Services
  - Projects
  - Contact
- Button behavior validation (non-actionable button checks)
- Form submission validation
- Basic security validation (XSS script detection)
- Screenshot capture for every test execution
- Allure step-wise reporting

## Features
- Page Object Model (POM)
- PyTest fixtures & parametrized tests
- Allure Reports with screenshots
- Centralized logging system
- Negative and positive scenario coverage

## How to Run
1. Install dependencies  
   `pip install -r requirements.txt`
2. Run tests  
   `pytest --alluredir=reports -v -s`
3. View reports  
   `allure serve reports`
