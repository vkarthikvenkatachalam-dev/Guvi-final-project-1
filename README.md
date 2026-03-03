# Project 1: Automated Testing of GUVI Web Application

## Overview
This project automates the testing of the web application [https://www.guvi.in](https://www.guvi.in) using the Playwright framework.  
The automation simulates user actions and validates key UI functionalities including page behavior, accessibility of critical elements, navigation flows, and logic functionalities.

---

## Objectives
- Verify that the GUVI web application loads correctly across browsers.
- Validate login, logout, and navigation flows.
- Ensure visibility and accessibility of critical UI elements.
- Provide reliable test execution reports for both positive and negative scenarios.

---

## Scope
- Cross‑browser validation (Chrome, Edge, Firefox, Safari).
- Coverage of positive and negative test scenarios.
- Automated logging of results for every test execution.
- Object‑oriented design principles applied to page objects.
- Exception handling for resilience and stability.

---

## Test Suite
### Implemented Test Cases
1. **URL Validation** – Verify that `https://www.guvi.in` loads without errors.
2. **Page Title** – Confirm title matches `GUVI | learn to code in your native language`.
3. **Login Button** – Ensure login button is visible and navigates to sign‑in page.
4. **Sign‑Up Button** – Ensure sign‑up button is visible and navigates to register page.
5. **Register Navigation** – Validate navigation to register page via sign‑up button.
6. **Valid Login** – Verify login with valid credentials redirects to dashboard.
7. **Invalid Login** – Verify login with invalid credentials shows error message.
8. **Menu Items** – Validate visibility of “Courses”, “LIVE Classes”, and “Practice”.
9. **Smart Widget (Dobby Assistant)** – Confirm chatbot widget is displayed.
10. **Logout** – Verify logout redirects user back to login/homepage.

---

## Project Structure# Project 1: Automated Testing of GUVI Web Application

## Overview
This project automates the testing of the web application [https://www.guvi.in](https://www.guvi.in) using the Playwright framework.  
The automation simulates user actions and validates key UI functionalities including page behavior, accessibility of critical elements, navigation flows, and logic functionalities.

---

## Objectives
- Verify that the GUVI web application loads correctly across browsers.
- Validate login, logout, and navigation flows.
- Ensure visibility and accessibility of critical UI elements.
- Provide reliable test execution reports for both positive and negative scenarios.

---

## Scope
- Cross‑browser validation (Chrome, Edge, Firefox, Safari).
- Coverage of positive and negative test scenarios.
- Automated logging of results for every test execution.
- Object‑oriented design principles applied to page objects.
- Exception handling for resilience and stability.

---

## Test Suite
### Implemented Test Cases
1. **URL Validation** – Verify that `https://www.guvi.in` loads without errors.
2. **Page Title** – Confirm title matches `GUVI | learn to code in your native language`.
3. **Login Button** – Ensure login button is visible and navigates to sign‑in page.
4. **Sign‑Up Button** – Ensure sign‑up button is visible and navigates to register page.
5. **Register Navigation** – Validate navigation to register page via sign‑up button.
6. **Valid Login** – Verify login with valid credentials redirects to dashboard.
7. **Invalid Login** – Verify login with invalid credentials shows error message.
8. **Menu Items** – Validate visibility of “Courses”, “LIVE Classes”, and “Practice”.
9. **Smart Widget (Dobby Assistant)** – Confirm chatbot widget is displayed.
10. **Logout** – Verify logout redirects user back to login/homepage.

---

## Project Structure
# Project 1: Automated Testing of GUVI Web Application

## Overview
This project automates the testing of the web application [https://www.guvi.in](https://www.guvi.in) using the Playwright framework.  
The automation simulates user actions and validates key UI functionalities including page behavior, accessibility of critical elements, navigation flows, and logic functionalities.

---

## Objectives
- Verify that the GUVI web application loads correctly across browsers.
- Validate login, logout, and navigation flows.
- Ensure visibility and accessibility of critical UI elements.
- Provide reliable test execution reports for both positive and negative scenarios.

---

## Scope
- Cross‑browser validation (Chrome, Edge, Firefox, Safari).
- Coverage of positive and negative test scenarios.
- Automated logging of results for every test execution.
- Object‑oriented design principles applied to page objects.
- Exception handling for resilience and stability.

---

## Test Suite
### Implemented Test Cases
1. **URL Validation** – Verify that `https://www.guvi.in` loads without errors.
2. **Page Title** – Confirm title matches `GUVI | learn to code in your native language`.
3. **Login Button** – Ensure login button is visible and navigates to sign‑in page.
4. **Sign‑Up Button** – Ensure sign‑up button is visible and navigates to register page.
5. **Register Navigation** – Validate navigation to register page via sign‑up button.
6. **Valid Login** – Verify login with valid credentials redirects to dashboard.
7. **Invalid Login** – Verify login with invalid credentials shows error message.
8. **Menu Items** – Validate visibility of “Courses”, “LIVE Classes”, and “Practice”.
9. **Smart Widget (Dobby Assistant)** – Confirm chatbot widget is displayed.
10. **Logout** – Verify logout redirects user back to login/homepage.

---

## Project Structure
project-root/
├── tests/
├── pages/
├── reports/
│   ├── report.html


## Running Tests
Run all tests:
```bash
pytest -v tests/

pytest -v tests/test_guvi.py

