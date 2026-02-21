import pytest

from pageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGen
from utilities import ExcelUtils


class Test_002_DDT_Login:
    base_URL = ReadConfig.getApplicationURl()
    path = ".//TestData/nopCommerce_testdata.xlsx"
    password = ReadConfig.getAdminPassword()
    logger = LogGen.loggen()

    @pytest.mark.regression
    def test_login_ddt(self, setup):
        self.driver = setup
        self.logger.info(f"=== Test running in {self.driver.capabilities['browserName']} browser ===")
        self.logger.info("=== Test: Data-Driven Login (Test_002_DDT_Login) ===")
        self.logger.info("Verifying login functionality with multiple sets of credentials")

        self.driver.get(self.base_URL)
        self.loginPage = LoginPage(self.driver)
        self.rows = ExcelUtils.get_row_count(self.path, 'Sheet1')

        list_status = []

        for row in range(2, self.rows + 1):
            self.username, self.password, self.exp_result = (
                ExcelUtils.read_data(self.path, 'Sheet1', row, i) for i in range(1, 4)
            )
            self.logger.info(f"Testing with Username: '{self.username}' | Expected Result: {self.exp_result}")

            # Perform login
            self.loginPage.setUserName(self.username)
            self.loginPage.setPassword(self.password)
            self.loginPage.clickLogin()

            actual_title = self.driver.title
            expected_title = "Dashboard / nopCommerce administration"

            # Validate result
            if actual_title == expected_title:
                if self.exp_result == "Pass":
                    self.logger.info("Login successful as expected. Test Case PASSED.")
                    self.try_logout()
                    list_status.append("Pass")
                else:
                    self.logger.error("Login succeeded unexpectedly. Test Case FAILED.")
                    self.driver.save_screenshot(".\\Screenshots\\test_login_DDT_unexpected_pass.png")
                    self.try_logout()
                    list_status.append("Fail")
            else:
                if self.exp_result == "Pass":
                    self.logger.error("Login failed unexpectedly. Test Case FAILED.")
                    self.driver.save_screenshot(".\\Screenshots\\test_login_DDT_unexpected_fail.png")
                    self.try_logout()
                    list_status.append("Fail")
                else:
                    self.logger.info("Login failed as expected. Test Case PASSED.")
                    self.try_logout()
                    list_status.append("Pass")

        # Final Test Result
        if "Fail" not in list_status:
            self.logger.info("All login scenarios passed. Data-Driven Login Test PASSED.")
            assert True
        else:
            self.logger.error("Some login scenarios failed. Data-Driven Login Test FAILED.")
            assert False

        self.logger.info("=== End of Test: Test_002_DDT_Login ===")

    def try_logout(self):
        try:
            self.loginPage.clickLogout()
            self.logger.info("Logged out successfully.")
        except Exception:
            self.logger.warning("Logout not performed or not required.")