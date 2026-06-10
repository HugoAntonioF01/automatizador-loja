import pytest
from selenium.webdriver.common.by import By
from time import sleep
from tests import conftest

@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.login
class TestCT02:
    def test_ct02_login_valido(self):

        driver = conftest.driver
        username = driver.find_element(By.ID, 'user-name')
        password = driver.find_element(By.ID, 'password')
        button = driver.find_element(By.ID, 'login-button')
        #
        username.send_keys('standard_user')
        password.send_keys('secret_sauce')
        sleep(2)
        button.click()
        sleep(6)
        #
        #produto = driver.find_element(By.XPATH, '//span[@class="title"]')
        assert driver.find_element(By.XPATH, '//span[@class="title"]').is_displayed()
        #
        sleep(6)
        driver.quit()

