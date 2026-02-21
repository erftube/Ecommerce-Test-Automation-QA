from selenium import webdriver
import pytest
from pytest_metadata.plugin import metadata_key

@pytest.fixture()
def setup(browser):
    # Initialize the WebDriver based on the browser value passed from CLI
    if browser == 'chrome':
        driver = webdriver.Chrome()
    elif browser == 'firefox':
        driver = webdriver.Firefox()
    elif browser == 'edge':
        driver = webdriver.Edge()
    elif browser == 'safari':
        driver = webdriver.Safari()
    else:
        # Default to Chrome if no valid browser is specified
        driver = webdriver.Chrome()

    driver.maximize_window()
    yield driver
    # Close the browser after test execution
    driver.close()


def pytest_addoption(parser):
    # Add custom command-line option to specify the browser
    parser.addoption("--browser")


@pytest.fixture()
def browser(request):
    # Retrieve the browser value provided via command-line option
    return request.config.getoption("--browser")


################ Pytest HTML Reports ########################

def pytest_configure(config):
    # Add custom environment details to the HTML report
    metadata = config.pluginmanager.getplugin("metadata")
    if metadata:
        config.stash[metadata_key]['Project Name'] = 'nop Commerce'
        config.stash[metadata_key]['Module Name'] = 'Login Page'
        config.stash[metadata_key]['Tester'] = 'Erfan'


@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    # Remove unwanted environment details from the HTML report
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)