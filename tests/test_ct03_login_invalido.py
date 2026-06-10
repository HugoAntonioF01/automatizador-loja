import pytest
from selenium.webdriver.common.by import By
from time import sleep

from tests import conftest

@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.login
class TestCT03:
    def test_ct03_login_invalido(self):
        driver = conftest.driver
        username = driver.find_element(By.ID, 'user-name')
        password = driver.find_element(By.ID, 'password')
        button = driver.find_element(By.ID, 'login-button')
        #
        username.send_keys('standard_user')
        password.send_keys('#######')
        sleep(2)
        button.click()
        sleep(6)
        #
        #produto = driver.find_elements(By.XPATH, '//span[@class="title"]')
        assert len(driver.find_elements(By.XPATH, '//span[@class="title"]')) == 0
        #
        sleep(6)
        driver.quit()

