from itertools import product
import pytest
from selenium.webdriver.common.by import By
from time import sleep
from tests import conftest

@pytest.mark.usefixtures("setup_teardown")
@pytest.mark.carrinho
class TestCT01:
    def test_ct01_adicionar_produtos_carrinho(self):
        driver = conftest.driver
        #fazendo Login
        username = driver.find_element(By.ID, 'user-name')
        password = driver.find_element(By.ID, 'password')
        button = driver.find_element(By.ID, 'login-button')

        username.send_keys('standard_user')
        password.send_keys('secret_sauce')
        sleep(2)
        button.click()
        sleep(5)
        produto = driver.find_element(By.XPATH, '//span[@class="title"]')

        #Caso apareça

        #
        #assert produto.is_displayed()
        #Adicionando produto mochila no carrinho
        mochila = driver.find_element(By.XPATH, "//*[text()='Sauce Labs Backpack']").click()
        sleep(2)
        add_carrinho = driver.find_element(By.XPATH, '//*[text()="Add to cart"]').click()
        sleep(2)
        #verificando se a mochila foi adicionada
        carrinho = driver.find_element(By.XPATH, '//*[@class="shopping_cart_link"]').click()
        sleep(2)
        assert driver.find_element(By.XPATH, "//*[text()='Sauce Labs Backpack']").is_displayed()
        #clicando em continuar para voltar para o menu de produtos
        continuar = driver.find_element(By.ID, "continue-shopping").click()

        sleep(2)
        #adicionando o produto biscicleta para o carrinho
        biscicleta = driver.find_element(By.XPATH, "//*[text()='Sauce Labs Bike Light']").click()
        sleep(2)
        add_carrinho = driver.find_element(By.XPATH, '//*[text()="Add to cart"]').click()
        sleep(2)
        carrinho = driver.find_element(By.XPATH, '//*[@class="shopping_cart_link"]').click()
        sleep(2)
        assert driver.find_element(By.XPATH, "//*[text()='Sauce Labs Backpack']").is_displayed()
        assert driver.find_element(By.XPATH, "//*[text()='Sauce Labs Bike Light']").is_displayed()
        sleep(2)
        driver.quit()
