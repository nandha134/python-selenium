
# Python Selenium Automation

My journey of learning browser automation using Python and Selenium WebDriver.

## Technologies

Technologies Used

Python 3.15

Selenium WebDriver 4.54.0

Pytest 9.2.0

pytest-html

pytest-repeat

Google Chrome

Git and GitHub
## Progress

### Completed
- Python installation and environment setup
- Virtual environment creation and activation
- Selenium installation
- Launching Chrome using Selenium
- Retrieving webpage title and URL
- Locating elements using ID and Tag Name
- Understanding find_element() and find_elements()

### Currently Learning
- Interacting with web elements
- Login automation
- XPath and other locators

## Practice Website
https://www.saucedemo.com/

- Implicit and Explicit Waits
- WebDriverWait and Expected Conditions
- Presence, Visibility and Clickability
- TimeoutException handling
- try, except and finally
- Login automation using explicit waits


- Installed Pytest
- Created and executed test functions
- Learned assertions
- Integrated Selenium with Pytest
- Automated positive and negative login tests
- Practised Pytest commands



- Pytest fixtures
- Fixture injection
- Setup and teardown using yield
- Browser fixture
- Fixture scopes
- Parametrized testing
- Data-driven login automation

- finsihed pom
- test suites
- end to end browser auotmation
- reusing code 
- element locating types




- parameterization
- logging in with 3 type of users


python-selenium/
│
├── pages/
│   ├── taskclass.py
│   ├── product_page.py
│   └── checkout_page.py
│
├── tests/
│   └── taskcls_exec.py
│
├── reports/
│   └── report.html
│
├── conftest.py
├── pytest.ini
├── .gitignore
└── README.md








Concepts Covered

1. Selenium Fundamentals

Python environment and virtual environment setup,
Launching and controlling Chrome using Selenium
Retrieving webpage titles and URLs
Locating elements using ID, Name, Tag Name, CSS Selector and XPath
find_element() and find_elements()
Interacting with web elements and forms

2. Waits and Exception Handling
Implicit and Explicit Waits
WebDriverWait and Expected Conditions
Presence, Visibility and Clickability
Handling TimeoutException
try, except and finally

3. Advanced Browser Interactions
Dropdowns, checkboxes and radio buttons
JavaScript alerts
Frames and multiple windows
ActionChains
Screenshots and JavaScript execution
Scrolling and navigation
Dynamic elements and advanced locators

4. Pytest
Creating and executing test functions
Assertions and test case validation
Selenium integration with Pytest
Positive and negative testing
Fixtures and fixture injection
Setup and teardown using yield
Fixture scopes
Parametrized testing
Data-driven login automation

5. Page Object Model (POM)
Separating page locators and methods
Creating reusable page classes
Organizing test files
Reusing methods across test cases

6. Test Automation and Reporting
End-to-end browser automation
SauceDemo login and cart automation
Product removal and checkout workflows
Executing complete test suites
Generating HTML test reports using pytest-html
Repeating tests using pytest-repeat
Automated Test Scenarios
Successful login
Locked-out user login
Invalid password login
Adding a product to the cart
Cart badge verification
Opening the shopping cart
Verifying cart products
Removing products
Checkout navigation
Checkout information submission
Order completion verification