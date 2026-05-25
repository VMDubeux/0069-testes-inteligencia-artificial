import pytest
import logging
import os
import subprocess
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.remote.remote_connection import LOGGER


# Configuração de dados de teste
class LoginTestData:
    """Dados de teste para login."""
    BASE_URL = "https://seubarriga.wcaquino.me/"
    EMAIL_VALIDO = "a@a"
    SENHA_VALIDA = "a"
    EMAIL_INVALIDO = "invalido@mail.com"
    SENHA_INVALIDA = "senha_errada"


class LoginPageLocators:
    """Localizadores dos elementos da página de login."""
    EMAIL_INPUT = (By.ID, "email")
    SENHA_INPUT = (By.ID, "senha")
    ENTRAR_BUTTON = (By.XPATH, "//button[text()='Entrar']")
    SUCCESS_ALERT = (By.XPATH, "//div[@class='alert alert-success']")
    ERROR_ALERT = (By.XPATH, "//div[@class='alert alert-danger']")


@pytest.fixture(scope="session")
def driver_config():
    """Fixture para configurar o driver do Selenium."""
    LOGGER.setLevel(logging.WARNING)
    os.environ["WDM_LOG_LEVEL"] = "0"
    
    opts = Options()
    opts.add_experimental_option("excludeSwitches", ["enable-logging"])
    opts.add_argument("--log-level=3")
    
    service = Service(
        ChromeDriverManager().install(),
        log_output=subprocess.DEVNULL
    )
    
    return {"opts": opts, "service": service}


@pytest.fixture
def driver(driver_config):
    """Fixture que fornece uma instância do driver do Selenium."""
    driver = webdriver.Chrome(
        service=driver_config["service"],
        options=driver_config["opts"]
    )
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):
    """Fixture que navega para a página de login."""
    driver.get(LoginTestData.BASE_URL)
    return driver


class TestLoginUI:
    """Testes para a funcionalidade de login da UI."""
    
    def test_login_com_credenciais_validas(self, login_page):
        """Testa login com credenciais válidas."""
        driver = login_page
        
        # Preencher email
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(LoginTestData.EMAIL_VALIDO)
        
        # Preencher senha
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        senha_input.clear()
        senha_input.send_keys(LoginTestData.SENHA_VALIDA)
        
        # Clicar no botão Entrar
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        entrar_button.click()
        
        # Aguardar e verificar mensagem de sucesso
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginPageLocators.SUCCESS_ALERT)
        )
        
        mensagem = driver.find_element(*LoginPageLocators.SUCCESS_ALERT).text
        assert "Bem vindo" in mensagem or "sucesso" in mensagem.lower(), \
            f"Mensagem de sucesso não encontrada. Recebida: {mensagem}"
    
    def test_login_com_email_invalido(self, login_page):
        """Testa login com email inválido."""
        driver = login_page
        
        # Preencher email inválido
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(LoginTestData.EMAIL_INVALIDO)
        
        # Preencher senha
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        senha_input.clear()
        senha_input.send_keys(LoginTestData.SENHA_VALIDA)
        
        # Clicar no botão Entrar
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        entrar_button.click()
        
        # Aguardar e verificar mensagem de erro
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginPageLocators.ERROR_ALERT)
        )
        
        mensagem = driver.find_element(*LoginPageLocators.ERROR_ALERT).text
        assert any(word in mensagem.lower() for word in ["erro", "credenciais", "problemas"]), \
            f"Mensagem de erro não encontrada. Recebida: {mensagem}"
    
    def test_login_com_senha_invalida(self, login_page):
        """Testa login com senha inválida."""
        driver = login_page
        
        # Preencher email
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(LoginTestData.EMAIL_VALIDO)
        
        # Preencher senha inválida
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        senha_input.clear()
        senha_input.send_keys(LoginTestData.SENHA_INVALIDA)
        
        # Clicar no botão Entrar
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        entrar_button.click()
        
        # Aguardar e verificar mensagem de erro
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginPageLocators.ERROR_ALERT)
        )
        
        mensagem = driver.find_element(*LoginPageLocators.ERROR_ALERT).text
        assert any(word in mensagem.lower() for word in ["erro", "credenciais", "problemas"]), \
            f"Mensagem de erro não encontrada. Recebida: {mensagem}"
    
    def test_login_sem_email(self, login_page):
        """Testa login sem preencher o email."""
        driver = login_page
        
        # Deixar email vazio
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        email_input.clear()
        
        # Preencher senha
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        senha_input.clear()
        senha_input.send_keys(LoginTestData.SENHA_VALIDA)
        
        # Clicar no botão Entrar
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        entrar_button.click()
        
        # Aguardar e verificar mensagem de erro
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginPageLocators.ERROR_ALERT)
        )
        
        mensagem = driver.find_element(*LoginPageLocators.ERROR_ALERT).text
        assert any(word in mensagem.lower() for word in ["obrigatório", "requerido", "erro"]), \
            f"Mensagem de erro não encontrada. Recebida: {mensagem}"
    
    def test_login_sem_senha(self, login_page):
        """Testa login sem preencher a senha."""
        driver = login_page
        
        # Preencher email
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        email_input.clear()
        email_input.send_keys(LoginTestData.EMAIL_VALIDO)
        
        # Deixar senha vazia
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        senha_input.clear()
        
        # Clicar no botão Entrar
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        entrar_button.click()
        
        # Aguardar e verificar mensagem de erro
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(LoginPageLocators.ERROR_ALERT)
        )
        
        mensagem = driver.find_element(*LoginPageLocators.ERROR_ALERT).text
        assert any(word in mensagem.lower() for word in ["obrigatório", "requerido", "erro"]), \
            f"Mensagem de erro não encontrada. Recebida: {mensagem}"
    
    def test_campos_email_e_senha_existem(self, login_page):
        """Testa se os campos de email e senha existem na página."""
        driver = login_page
        
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        
        assert email_input is not None, "Campo de email não encontrado"
        assert senha_input is not None, "Campo de senha não encontrado"
        assert entrar_button is not None, "Botão Entrar não encontrado"
    
    def test_campo_email_é_visivel(self, login_page):
        """Testa se o campo de email é visível."""
        driver = login_page
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        assert email_input.is_displayed(), "Campo de email não está visível"
    
    def test_campo_senha_é_visivel(self, login_page):
        """Testa se o campo de senha é visível."""
        driver = login_page
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        assert senha_input.is_displayed(), "Campo de senha não está visível"
    
    def test_botao_entrar_é_visivel(self, login_page):
        """Testa se o botão Entrar é visível."""
        driver = login_page
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        assert entrar_button.is_displayed(), "Botão Entrar não está visível"


class TestLoginPageElements:
    """Testes para validar elementos da página de login."""
    
    def test_tipo_input_email(self, login_page):
        """Testa se o campo email é do tipo email."""
        driver = login_page
        email_input = driver.find_element(*LoginPageLocators.EMAIL_INPUT)
        tipo = email_input.get_attribute("type")
        assert tipo == "email", f"Campo email deveria ser do tipo 'email', recebido: {tipo}"
    
    def test_tipo_input_senha(self, login_page):
        """Testa se o campo senha é do tipo password."""
        driver = login_page
        senha_input = driver.find_element(*LoginPageLocators.SENHA_INPUT)
        tipo = senha_input.get_attribute("type")
        assert tipo == "password", f"Campo senha deveria ser do tipo 'password', recebido: {tipo}"
    
    def test_botao_entrar_é_habilitado(self, login_page):
        """Testa se o botão Entrar está habilitado."""
        driver = login_page
        entrar_button = driver.find_element(*LoginPageLocators.ENTRAR_BUTTON)
        assert entrar_button.is_enabled(), "Botão Entrar não está habilitado"
