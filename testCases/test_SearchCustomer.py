import ast
import datetime
import time
import pytest
from selenium.webdriver.common.by import By
from pageObjects.SearchCustomerPage import SearchCustomer
from pageObjects.LoginPage import LoginPage
from pageObjects.AddNewCustomerPage import AddNewCustomer
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
from utilities.GenerateRandomNewCustomerData import getDataForSearch


class Test_SearchCustomer_003:
    base_URL = ReadConfig.getApplicationURl()
    username = ReadConfig.getAdminEmail()
    password = ReadConfig.getAdminPassword()
    logger = LogGen.loggen()

    @pytest.fixture
    def search_setup(self, setup):
        self.logger.info("=== Test: Search Customer (Test_SearchCustomer_003) ===")
        self.logger.info("=== Test Setup Started ===")

        # Initialize WebDriver
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()
        self.driver.get(self.base_URL)

        # Login
        self.logger.info("Logging in as admin")
        self.login = LoginPage(self.driver)
        self.login.setUserName(self.username)
        self.login.setPassword(self.password)
        self.login.clickLogin()

        # Navigate to Customer Search page
        self.logger.info("Navigating to Customer Search page")
        self.navigate_search_page = AddNewCustomer(self.driver)
        self.navigate_search_page.clickOnCustomersMenu()
        self.navigate_search_page.clickOnCustomersSubMenu()

        self.logger.info("=== Test Setup Completed ===")
        yield self.driver
        self.logger.info("=== Test Completed ===")

    def search_customer_setup(self, search_setup, search_by):
        self.driver = search_setup
        self.search_by = search_by
        self.search_value = getDataForSearch()

        self.yesterday_date = (datetime.datetime.today() - datetime.timedelta(days=1)).strftime('%m/%d/%Y')
        self.today = datetime.datetime.today().strftime('%m/%d/%Y')

        self.search_customer = SearchCustomer(self.driver)
        self.logger.info(f"Searching customers by: {self.search_by}")

        # Fill search criteria
        if self.search_by == "Email":
            self.search_customer.setEmail(self.search_value['email'])
        elif self.search_by == "FirstName":
            self.search_customer.setFirstName(self.search_value['first_name'])
        elif self.search_by == "LastName":
            self.search_customer.setLastName(self.search_value['last_name'])
        elif self.search_by == "BirthDate":
            dob = self.search_value['birth_date'].split('-')
            self.search_customer.setBirthMonth(int(dob[0]))
            self.search_customer.setBirthDay(int(dob[1]))
        elif self.search_by == "RegistrationDate":
            self.search_customer.setRegistrationDateFrom(self.yesterday_date)
            self.search_customer.setRegistrationDateTo(self.today)
        elif self.search_by == "LastActivityDate":
            self.search_customer.setLastActivityDateFrom(self.yesterday_date)
            self.search_customer.setLastActivityDateTo(self.today)
        elif self.search_by == "Company":
            self.search_customer.setCompany(self.search_value['company_name'])
        elif self.search_by == "CustomerRole":
            c_role = ast.literal_eval(self.search_value['customer_role'])
            self.search_customer.setCustomerRole(c_role)

        # Execute search
        self.search_customer.clickSearchButton()
        time.sleep(1)
        table_data = self.search_customer.getTableData()

        # Evaluate results
        screenshot_base = f".//Screenshots/SearchCustomer_{self.search_by}_"
        element = self.driver.find_element(By.XPATH, "//*[@id='customers-grid']")

        if self.search_value['email'] in table_data:
            self.logger.info("Search Result: Data found as expected. Test PASSED.")
            element.screenshot(screenshot_base + "DataFound_PASS.png")
            assert True
        elif self.search_customer.no_result_found_message in table_data:
            self.logger.info("Search Result: No data found as expected. Test PASSED.")
            element.screenshot(screenshot_base + "DataNotExists_PASS.png")
            assert True
        else:
            self.logger.error("Search Result: Unexpected outcome. Test FAILED.")
            element.screenshot(screenshot_base + "DataFound_FAIL.png")
            assert False

    # Individual search tests
    @pytest.mark.sanity
    @pytest.mark.regression
    def test_search_by_email(self, search_setup):
        self.search_customer_setup(search_setup, 'Email')

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_search_by_firstname(self, search_setup):
        self.search_customer_setup(search_setup, 'FirstName')

    @pytest.mark.regression
    def test_search_by_lastname(self, search_setup):
        self.search_customer_setup(search_setup, 'LastName')

    @pytest.mark.regression
    def test_search_by_birthdate(self, search_setup):
        self.search_customer_setup(search_setup, 'BirthDate')

    @pytest.mark.regression
    def test_search_by_registration_date(self, search_setup):
        self.search_customer_setup(search_setup, 'RegistrationDate')

    @pytest.mark.regression
    def test_search_by_activity_date(self, search_setup):
        self.search_customer_setup(search_setup, 'LastActivityDate')

    @pytest.mark.regression
    def test_search_by_company_name(self, search_setup):
        self.search_customer_setup(search_setup, 'Company')

    @pytest.mark.regression
    def test_search_by_customer_role(self, search_setup):
        self.search_customer_setup(search_setup, 'CustomerRole')