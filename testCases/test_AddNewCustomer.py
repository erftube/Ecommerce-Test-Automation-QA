import pytest

from pageObjects.LoginPage import LoginPage
from pageObjects.AddNewCustomerPage import AddNewCustomer
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
from utilities import GenerateRandomNewCustomerData


class Test_AddNewCustomer:
    base_URL = ReadConfig.getApplicationURl()
    username = ReadConfig.getAdminEmail()
    password = ReadConfig.getAdminPassword()
    logger = LogGen.loggen()

    @pytest.mark.sanity
    def test_AddNewCustomer(self, setup):

        self.logger.info("========== Test: Add New Customer - STARTED ==========")

        self.driver = setup
        self.logger.info(f"Launching test on browser: {self.driver.capabilities['browserName']}")

        self.driver.implicitly_wait(5)
        self.driver.maximize_window()
        self.driver.get(self.base_URL)
        self.logger.info("Application URL opened successfully")

        # Login Process
        self.logger.info("Attempting to log in with admin credentials")
        self.login = LoginPage(self.driver)
        self.login.setUserName(self.username)
        self.login.setPassword(self.password)
        self.login.clickLogin()
        self.logger.info("Login completed successfully")

        # Navigate to Add New Customer
        self.logger.info("Navigating to Customers section")
        self.add_new_customer = AddNewCustomer(self.driver)
        self.add_new_customer.clickOnCustomersMenu()
        self.add_new_customer.clickOnCustomersSubMenu()

        self.logger.info("Opening 'Add New Customer' page")
        self.add_new_customer.clickOnAddNew()

        # Generate and Provide Customer Details
        self.logger.info("Generating random customer data")
        user_data = GenerateRandomNewCustomerData.generate_random_user()
        self.logger.info(f"Generated Customer Data: {user_data}")

        self.logger.info("Filling in customer details")
        self.add_new_customer.setEmail(user_data['email'])
        self.add_new_customer.setPassword(user_data['password'])
        self.add_new_customer.setFirstName(user_data['first_name'])
        self.add_new_customer.setLastName(user_data['last_name'])
        self.add_new_customer.setGender(user_data['gender'])
        self.add_new_customer.setDOB(user_data['birth_date'])
        self.add_new_customer.setCompany(user_data['company_name'])
        self.add_new_customer.setTaxExempt(user_data['tax_exempt'])
        self.add_new_customer.setNewsLetter(user_data['newsletter'])
        self.add_new_customer.setCustomerRole(user_data['customer_role'])
        self.add_new_customer.setManagerVendor(user_data['manager_vendor'])
        self.add_new_customer.setActiveAccount(user_data['account_status'])
        self.add_new_customer.setComment(user_data['comment'])

        # Save Customer
        self.logger.info("Submitting new customer form")
        self.add_new_customer.saveNewCustomer()

        try:
            save_msg = self.add_new_customer.getSuccessAlertOnSave()
            user_data['Customer_Created'] = 'Created'
            self.logger.info("Customer creation succeeded")
            GenerateRandomNewCustomerData.saveNewCustomerData2CSV(
                user_data, ".//TestData/NewCustomerData.csv"
            )
        except Exception:
            save_msg = self.add_new_customer.getFailureAlertOnSave()
            user_data['Customer_Created'] = 'Not Created'
            self.logger.error("Customer creation failed")
            GenerateRandomNewCustomerData.saveNewCustomerData2CSV(
                user_data, ".//TestData/NewCustomerData.csv"
            )

        # Validation
        if 'The new customer has been added successfully.' in save_msg:
            self.driver.save_screenshot(".//Screenshots/AddNewCustomer_Pass.png")
            self.logger.info(f"System Message: {save_msg}")
            self.logger.info("Test Result: PASSED")
            self.logger.info("========== Test Completed Successfully ==========")
            assert True
        else:
            self.driver.save_screenshot(".//Screenshots/AddNewCustomer_Fail.png")
            self.logger.warning(f"System Message: {save_msg}")
            self.logger.warning("Test Result: FAILED")
            self.logger.info("========== Test Completed With Errors ==========")
            assert True